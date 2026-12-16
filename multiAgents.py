# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from django.contrib.admin import action
from django.db.migrations import state

from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        legalMoves = gameState.getLegalActions()

        # Avoid STOP if other actions are available.
        if len(legalMoves) > 1 and Directions.STOP in legalMoves:
            legalMoves.remove(Directions.STOP)

        actionScores = []

        for action in legalMoves:

            # Generate the successor state.
            successor = gameState.generatePacmanSuccessor(action)

            # Evaluate the successor state.
            score = self.evaluationFunction(gameState, action)

            # Consider Pacman's future movement options.
            futureMoves = successor.getLegalActions()

            mobilityBonus = 0.2 * len(futureMoves)

            # Calculate the combined score.
            totalScore = score + mobilityBonus

            actionScores.append((totalScore, action))

        # Find the highest score.
        bestScore = max(score for score, action in actionScores)

        # Allow a small tolerance for nearly equal scores.
        bestActions = [
            action for score, action in actionScores
            if score >= bestScore - 0.01
        ]

        # Randomly select among the best actions.
        return random.choice(bestActions)
        #return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"

        # Start with the successor state's score.
        score = successorGameState.getScore()

        # Encourage Pacman to move towards the nearest food.
        foodList = newFood.asList()

        if foodList:
            foodDistances = [
                manhattanDistance(newPos, food)
                for food in foodList
                ]
            closestFood = min(foodDistances)
            score += 10.0 / (closestFood + 1)

        # Encourage eating food and reducing remaining food.
        score -= 2.0 * len(foodList)

        # Evaluate the positions of ghosts.
        for ghost, scaredTime in zip(newGhostStates, newScaredTimes):

            ghostPos = ghost.getPosition()
            distance = manhattanDistance(newPos, ghostPos)

            if scaredTime > 0:
                # Encourage Pacman to approach frightened ghosts.
                score += 15.0 / (distance + 1)
            else:
                # Avoid dangerous ghosts.
                if distance == 0:
                    score -= 1000
                elif distance <= 2:
                    score -= 50.0 / distance

        # Encourage Pacman to collect power capsules.
        capsules = successorGameState.getCapsules()

        if capsules:
            capsuleDistances = [
                manhattanDistance(newPos, capsule)
                for capsule in capsules
            ]

            score += 5.0 / (min(capsuleDistances) + 1)

        # Penalise stopping unnecessarily.
        if action == Directions.STOP:
            score -= 5

        return score

        return successorGameState.getScore()

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """  
    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        numAgents = gameState.getNumAgents()

        def minimax(state, agentIndex, depth):

            # Stop searching at terminal states or maximum depth.
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)

            if not legalActions:
                return self.evaluationFunction(state)

            # Determine the next agent.
            nextAgent = (agentIndex + 1) % numAgents

            # Increase depth after all ghosts have moved.
            nextDepth = depth + 1 if nextAgent == 0 else depth

            # Pacman is the MAX player.
            if agentIndex == 0:

                bestValue = float("-inf")

                for action in legalActions:

                    successor = state.generateSuccessor(
                        agentIndex, action
                )

                value = minimax(
                    successor, nextAgent, nextDepth
                )

                bestValue = max(bestValue, value)

                return bestValue

            # Ghosts are the MIN players.
            else:

                bestValue = float("inf")

                for action in legalActions:

                    successor = state.generateSuccessor(
                        agentIndex, action
                )

                value = minimax(
                    successor, nextAgent, nextDepth
                )

                bestValue = min(bestValue, value)

                return bestValue

        # Select Pacman's best action.
        legalActions = gameState.getLegalActions(0)

        if not legalActions:
            return Directions.STOP

        bestAction = None
        bestValue = float("-inf")

        for action in legalActions:

                successor = gameState.generateSuccessor(0, action)

                # The first ghost moves next.
                nextAgent = 1 if numAgents > 1 else 0

                nextDepth = 0 if numAgents > 1 else 1

                value = minimax(
                    successor, nextAgent, nextDepth
                )

                if value > bestValue:
                    bestValue = value
                    bestAction = action

        return bestAction
    
        #util.raiseNotDefined()

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        numAgents = gameState.getNumAgents()

        def alphaBeta(state, agentIndex, depth, alpha, beta):

            # Check for terminal states or maximum depth.
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)

            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent = (agentIndex + 1) % numAgents

            nextDepth = depth + 1 if nextAgent == 0 else depth

            # MAX node: Pacman.
            if agentIndex == 0:

                value = float("-inf")

                for action in legalActions:

                    successor = state.generateSuccessor(
                        agentIndex, action
                )

                    value = max(
                        value,
                        alphaBeta(
                            successor,
                            nextAgent,
                            nextDepth,
                            alpha,
                            beta
                        )
                    )

                    alpha = max(alpha, value)

                    # Prune unnecessary branches.
                    if alpha >= beta:
                        break

                return value

            # MIN node: Ghost.
            else:

                value = float("inf")

                for action in legalActions:

                    successor = state.generateSuccessor(
                        agentIndex, action
                )

                    value = min(
                        value,
                        alphaBeta(
                            successor,
                            nextAgent,
                            nextDepth,
                            alpha,
                            beta
                        )
                    )
                

                    beta = min(beta, value)

                    # Prune unnecessary branches.
                    if alpha >= beta:
                        break

                return value

        legalActions = gameState.getLegalActions(0)

        if not legalActions:
            return Directions.STOP

        bestAction = None
        bestValue = float("-inf")

        alpha = float("-inf")
        beta = float("inf")

        for action in legalActions:

            successor = gameState.generateSuccessor(0, action)

            nextAgent = 1 if numAgents > 1 else 0

            nextDepth = 0 if numAgents > 1 else 1

            value = alphaBeta(
                successor,
                nextAgent,
                nextDepth,
                alpha,
                beta
            )

            if value > bestValue:
                bestValue = value
                bestAction = action

            alpha = max(alpha, bestValue)

        return bestAction

        #util.raiseNotDefined()

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        numAgents = gameState.getNumAgents()

        def expectimax(state, agentIndex, depth):

            # Stop at terminal states or maximum depth.
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)

            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent = (agentIndex + 1) % numAgents

            nextDepth = depth + 1 if nextAgent == 0 else depth

            # MAX node: Pacman.
            if agentIndex == 0:

                values = []

                for action in legalActions:

                    successor = state.generateSuccessor(
                     agentIndex, action
                    )

                    value = expectimax(
                        successor, nextAgent, nextDepth
                    )

                    values.append(value)

                return max(values)

            # CHANCE node: Ghost.
            else:

                totalValue = 0

                # Assume all ghost actions are equally likely.
                probability = 1.0 / len(legalActions)

                for action in legalActions:

                    successor = state.generateSuccessor(
                        agentIndex, action
                    )

                    value = expectimax(
                        successor, nextAgent, nextDepth
                    )

                    totalValue += probability * value

                return totalValue

        legalActions = gameState.getLegalActions(0)

        if not legalActions:
            return Directions.STOP

        bestAction = None
        bestValue = float("-inf")

        for action in legalActions:

            successor = gameState.generateSuccessor(0, action)

            nextAgent = 1 if numAgents > 1 else 0

            nextDepth = 0 if numAgents > 1 else 1

            value = expectimax(
                successor, nextAgent, nextDepth
            )

            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction

        #util.raiseNotDefined()

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"
    
    # Handle terminal states.
    if currentGameState.isWin():
        return float("inf")

    if currentGameState.isLose():
        return float("-inf")

    pacmanPos = currentGameState.getPacmanPosition()

    food = currentGameState.getFood().asList()

    capsules = currentGameState.getCapsules()

    ghostStates = currentGameState.getGhostStates()

    # Begin with the current game score.
    score = currentGameState.getScore()

    # ------------------------------------------------
    # 1. Food evaluation
    # ------------------------------------------------

    # Penalise the number of remaining food pellets.
    score -= 4.0 * len(food)

    # Reward Pacman for approaching the nearest food.
    if food:

        foodDistances = [
            manhattanDistance(pacmanPos, foodPos)
            for foodPos in food
        ]

        closestFood = min(foodDistances)

        score += 10.0 / (closestFood + 1)

    # ------------------------------------------------
    # 2. Capsule evaluation
    # ------------------------------------------------

    # Encourage Pacman to collect power capsules.
    score -= 10.0 * len(capsules)

    if capsules:

        capsuleDistances = [
            manhattanDistance(pacmanPos, capsule)
            for capsule in capsules
        ]

        closestCapsule = min(capsuleDistances)

        score += 8.0 / (closestCapsule + 1)

    # ------------------------------------------------
    # 3. Ghost evaluation
    # ------------------------------------------------

    for ghost in ghostStates:

        ghostPos = ghost.getPosition()

        distance = manhattanDistance(
            pacmanPos, ghostPos
        )

        scaredTime = ghost.scaredTimer

        if scaredTime > 0:

            # Reward approaching frightened ghosts.
            score += 20.0 / (distance + 1)

            # Additional reward if Pacman can reach them
            # while they are still frightened.
            if distance <= scaredTime:
                score += 15.0

        else:

            # Penalise dangerous ghosts nearby.
            if distance == 0:
                score -= 1000

            elif distance == 1:
                score -= 200

            elif distance == 2:
                score -= 100

            elif distance == 3:
                score -= 40

    # ------------------------------------------------
    # 4. Encourage winning and surviving
    # ------------------------------------------------

    if currentGameState.getNumFood() == 0:
        score += 500

    return score


    # Abbreviation
    better = betterEvaluationFunction
    #My code for better evaluation function is above.
    #util.raiseNotDefined()

# Abbreviation
better = betterEvaluationFunction
