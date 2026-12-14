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
        score = successorGameState.getScore()
        foodList = newFood.asList()

        #This conditional block check for food Incentives of pacman
        # check for presence of a food pellet 
        if foodList:
            # calculates the distance of closest food pillet
            minFoodDist = min(manhattanDistance(newPos, food) for food in foodList)
           # reciprocal reward formula to give pacman best reward and keep moving closer to ther dots 
            score += 10.0 / (minFoodDist + 1)
            # avoid pacman from hovering in eating last food pellet
            score -= 0.0 * len(foodList)

        # code implemented to deal with Ghost
        # loop to check every ghost
        for ghost in newGhostStates: # collecte the currect position (x, y) of ghost 
            ghostPos = ghost.getPosition() # computes distance of pacman from ghost
            ghost_dist = manhattanDistance(newPos, ghostPos) #check to ensure timer is above zero making ghost eadable 
        if ghost.scaredTimer > 0: #avoid division by 0 if pacman hits ghost at ghost_dist = 0
            if ghost_dist > 0:
                    # increase score
                score += 2000.0 / ghost_dist
            else:
                if ghost_dist < 2: # if ghost is close to pacman
                        return -float('inf') # flag as deadly move
                score -= 8.0 / ghost_dist #penalty to avoid pacman from getting too close to ghost
      #  print ("Value", newGhostStates)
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
        
        def minimax(agentIndex, depth, state):
        # Define the base case for the game to avoid continuous loop of the min and max functions
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)
        # check to see how many valid moves pacman have left, if none EvaluationFunciton ceates one
            legalMoves = state.getLegalActions(agentIndex)
            if not legalMoves:
                return self.evaluationFunction(state)

        # Determine the turn for pacman and ghosts to move only when nextAgent==0 means pacman turn again and depth increaases by 1
            nextAgent = (agentIndex + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth

        # Maximizer to make pacman run will stop when finish when not legal moves left 
            if agentIndex == 0:
                #start from lowest possible score and move up
                bestScore = float('-inf')
                for action in legalMoves:
                    successor = state.generateSuccessor(agentIndex, action)
                    score = minimax(nextAgent, nextDepth, successor)
                    bestScore = max(bestScore, score)
                return bestScore

        # Minimizer to make the ghost chase after packman with agentIndex >= 1
            else:
        # start from highest possible score and move down
                bestScore = float('inf')
                for action in legalMoves:
                    successor = state.generateSuccessor(agentIndex, action)
                    score = minimax(nextAgent, nextDepth, successor)
                    bestScore = min(bestScore, score)
                return bestScore
    # pacman makes a decision to move and take the best action based on bestscore 
        bestAction = None
        bestScore = float('-inf')

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            score = minimax(1, 0, successor)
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
        "*** YOUR CODE HERE ***"
        # define alphabeta function with 2 additional variables 'alpha and 'beta'
        def alphabeta(agentIndex, depth, state,alpha, beta):
        # Define the base case for the game to avoid continuous loop of the min and max functions
            if state.isWin() or state.isLose() or depth == self.depth:
                    return self.evaluationFunction(state)
        # check to see how many valid moves pacman have left, if none EvaluationFunciton ceates one
            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)
        
        # Determine the turn for pacman and ghosts to move only when nextAgent==0 means pacman turn again and depth increaases by 1
            nextAgent = (agentIndex + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth
        
        # Maximizer to make pacman run in a direction based on alphabeta pruning of its legalActions left 
            if agentIndex == 0:
                value = float('-inf')
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                   # try to predict the best move of ghost using alphabeta
                    value = max(value, alphabeta(nextAgent, nextDepth, successor, alpha, beta))
                    if value > beta: 
                        return value
                    alpha = max(alpha, value)  
                return value 
        
            # Minimizer (Ghosts: agentIndex >= 1)
            else:
                value = float('inf')
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                    value = min(value, alphabeta(nextAgent, nextDepth, successor, alpha, beta))
                    if value < alpha: 
                        return value 
                    beta = min (beta, value)
                return value
                            
            # Root call: Pacman (agentIndex 0) chooses the action with the highest minimax score
        bestAction = None
        bestScore = float('-inf')
        alpha = float('-inf') # pacman best option overall 
        beta = float('inf') # the worse move for the ghost to pacman's benefit 
    
        # Determine the turn for pacman and ghosts to move only when nextAgent==0 means pacman turn again and depth increaases by 1
        nextAgent = 1 % gameState.getNumAgents()
        nextDepth = 1 if nextAgent == 0 else 0

        # The alphabeta pruning to determine pacman best move 
        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            score = alphabeta(nextAgent, nextDepth, successor,alpha, beta)
          # update score and action if guarantees move better that present move
            if score > bestScore:
                bestScore = score
                bestAction = action
                #directly checks the move action and prunes once not better than present action 
            if bestScore > beta:
                return bestAction
            # always updates alpha with the best score prunning in the process
            alpha = max(alpha, bestScore)
        return bestAction   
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
class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        def expectimax(agentIndex, depth, state):
            # Base case: game over or max depth reached
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            # Determine next agent and increment depth only when wrapping back to Pacman
            nextAgent = (agentIndex + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth

            # Pacman's turn (Max node)
            if agentIndex == 0:
                bestValue = float('-inf')
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                    bestValue = max(bestValue, expectimax(nextAgent, nextDepth, successor))
                return bestValue

            # Ghost's turn (Chance / Expectation node)
            else:
                expectedValue = 0.0
                probability = 1.0 / len(legalActions)
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                    expectedValue += probability * expectimax(nextAgent, nextDepth, successor)
                return expectedValue

        # Root level: Pacman picks the action with the highest expected value
        bestAction = None
        bestScore = float('-inf')
        nextAgent = 1 % gameState.getNumAgents()
        nextDepth = 1 if nextAgent == 0 else 0

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            score = expectimax(nextAgent, nextDepth, successor)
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
    "*** YOUR CODE HERE ***"
def betterEvaluationFunction(currentGameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: Combines the current game score with inverse distances to the
    closest food, active capsules, and scared ghosts, while applying a heavy
    penalty when an active ghost is within striking distance.
    """
    if currentGameState.isWin():
        return float('inf')
    if currentGameState.isLose():
        return float('-inf')

    pacmanPos = currentGameState.getPacmanPosition()
    foodList = currentGameState.getFood().asList()
    ghostStates = currentGameState.getGhostStates()
    capsules = currentGameState.getCapsules()

    # Start with the built-in game score (rewards eating food/ghosts and penalizes time)
    score = currentGameState.getScore()

    # 1. Food: reward being close to the nearest food pellet and having fewer pellets left
    if foodList:
        minFoodDist = min(manhattanDistance(pacmanPos, food) for food in foodList)
        score += 10.0 / minFoodDist
        score -= 4.0 * len(foodList)

    # 2. Capsules: encourage grabbing power pellets when available
    if capsules:
        minCapsuleDist = min(manhattanDistance(pacmanPos, cap) for cap in capsules)
        score += 15.0 / minCapsuleDist
        score -= 20.0 * len(capsules)

    # 3. Ghosts: chase scared ghosts for bonus points, avoid active ghosts
    for ghost in ghostStates:
        ghostPos = ghost.getPosition()
        dist = manhattanDistance(pacmanPos, ghostPos)

        if ghost.scaredTimer > 0:
            # Chase scared ghost if Pacman can reach it before the timer runs out
            if dist > 0 and dist < ghost.scaredTimer:
                score += 200.0 / dist
        else:
            # Danger zone: penalize getting too close to an active ghost
            if dist <= 1:
                score -= 500.0
            elif dist <= 3:
                score -= 50.0 / dist

    return score


# Abbreviation
better = betterEvaluationFunction
