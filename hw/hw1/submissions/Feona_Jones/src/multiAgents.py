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

        return legalMoves[chosenIndex]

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

        
        # Begin with Pacman's score after the proposed move
        score = successorGameState.getScore()

        # Encourage Pacman to move toward food
        foodPositions = newFood.asList()

        if foodPositions:
            distances = [
                manhattanDistance(newPos, food)
                for food in foodPositions
            ]
            score += 10 / (min(distances) + 1)

        # Evaluate ghost danger
        for ghost in newGhostStates:
            distance = manhattanDistance(
                newPos, ghost.getPosition()
            )

            if ghost.scaredTimer > 0:
                score += 4 / (distance + 1)
            elif distance <= 1:
                score -= 200
            elif distance == 2:
                score -= 10

        # Discourage Pacman from standing still
        if action == Directions.STOP:
            score -= 5

        return score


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
        
        numAgents = gameState.getNumAgents()

        def minimax(state, depth, agentIndex):
            # Stop searching at the depth limit or end of game
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            actions = state.getLegalActions(agentIndex)

            if not actions:
                return self.evaluationFunction(state)

            # Determine whose turn comes next
            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth

            values = []

            for action in actions:
                successor = state.generateSuccessor(
                    agentIndex, action
                )
                value = minimax(
                    successor, nextDepth, nextAgent
                )
                values.append(value)

            # Pacman maximizes; ghosts minimize
            if agentIndex == 0:
                return max(values)
            else:
                return min(values)

        bestScore = float("-inf")
        bestAction = Directions.STOP

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)

            nextAgent = 1 % numAgents
            nextDepth = 1 if nextAgent == 0 else 0

            score = minimax(
                successor, nextDepth, nextAgent
            )

            if score > bestScore:
                bestScore = score
                bestAction = action

        return bestAction


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        
        numAgents = gameState.getNumAgents()

        def alphabeta(state, depth, agentIndex, alpha, beta):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            actions = state.getLegalActions(agentIndex)

            if not actions:
                return self.evaluationFunction(state)

            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth

            if agentIndex == 0:
                best = float("-inf")

                for action in actions:
                    successor = state.generateSuccessor(
                        agentIndex, action
                    )
                    score = alphabeta(
                        successor, nextDepth, nextAgent,
                        alpha, beta
                    )
                    best = max(best, score)

                    if best > beta:
                        return best

                    alpha = max(alpha, best)

                return best

            else:
                best = float("inf")

                for action in actions:
                    successor = state.generateSuccessor(
                        agentIndex, action
                    )
                    score = alphabeta(
                        successor, nextDepth, nextAgent,
                        alpha, beta
                    )
                    best = min(best, score)

                    if best < alpha:
                        return best

                    beta = min(beta, best)

                return best

        bestScore = float("-inf")
        bestAction = Directions.STOP
        alpha = float("-inf")
        beta = float("inf")

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)

            nextAgent = 1 % numAgents
            nextDepth = 1 if nextAgent == 0 else 0

            score = alphabeta(
                successor, nextDepth, nextAgent,
                alpha, beta
            )

            if score > bestScore:
                bestScore = score
                bestAction = action

            alpha = max(alpha, bestScore)

        return bestAction


class ExpectimaxAgent(MultiAgentSearchAgent):
    """Expectimax: Pacman maximizes, random ghosts average."""

    def getAction(self, gameState: GameState):
        numAgents = gameState.getNumAgents()

        def expectimax(state, depth, agentIndex):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state)

            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + (1 if nextAgent == 0 else 0)

            values = []
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                values.append(expectimax(
                    successor, nextDepth, nextAgent
                ))

            if agentIndex == 0:
                return max(values)
            return sum(values) / len(values)

        bestScore = float("-inf")
        bestAction = Directions.STOP

        nextAgent = 1 % numAgents
        nextDepth = 1 if nextAgent == 0 else 0

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            score = expectimax(successor, nextDepth, nextAgent)

            if score > bestScore:
                bestScore = score
                bestAction = action

        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    
    # Reward good game states
    if currentGameState.isWin():
        return float("inf")

    if currentGameState.isLose():
        return float("-inf")

    score = currentGameState.getScore()
    pacmanPos = currentGameState.getPacmanPosition()

    # Encourage Pacman to collect food
    foodList = currentGameState.getFood().asList()
    score -= 5 * len(foodList)

    if foodList:
        nearestFood = min(
            manhattanDistance(pacmanPos, food)
            for food in foodList
        )
        score += 12 / (nearestFood + 1)

    # Encourage collecting power capsules
    capsules = currentGameState.getCapsules()
    score -= 15 * len(capsules)

    if capsules:
        nearestCapsule = min(
            manhattanDistance(pacmanPos, capsule)
            for capsule in capsules
        )
        score += 6 / (nearestCapsule + 1)

    # Evaluate danger and scared ghosts
    for ghost in currentGameState.getGhostStates():
        distance = manhattanDistance(
            pacmanPos, ghost.getPosition()
        )

        if ghost.scaredTimer > 0:
            if distance < ghost.scaredTimer:
                score += 24 / (distance + 1)
        else:
            if distance <= 1:
                score -= 150
            elif distance == 2:
                score -= 35
            else:
                score -= 3 / (distance + 1)

    return score

# Abbreviation
better = betterEvaluationFunction
