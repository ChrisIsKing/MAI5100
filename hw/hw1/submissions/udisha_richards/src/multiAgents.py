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
        if foodList:
            nearestFood = min(manhattanDistance(newPos, f) for f in foodList)
            score += 1.0 / nearestFood

        for ghost, scared in zip(newGhostStates, newScaredTimes):
            d = manhattanDistance(newPos, ghost.getPosition())
            if d <= 1 and scared == 0:
                score -= 500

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
        def value(state, agentIndex, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            actions = state.getLegalActions(agentIndex)
            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == state.getNumAgents():
                nextAgent = 0
                nextDepth = depth + 1

            values = [value(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth)
              for a in actions]

            if agentIndex == 0:
                return max(values)
            return min(values)

        bestAction = None
        bestValue = float("-inf")
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1, 0)
            if v > bestValue:
                bestValue = v
                bestAction = a
        return bestAction

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
    
        """
        def value(state, agentIndex, depth, alpha, beta):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == state.getNumAgents():
                nextAgent = 0
                nextDepth = depth + 1

            if agentIndex == 0:  # Pacman: MAX
                v = float("-inf")
                for a in state.getLegalActions(agentIndex):
                    child = state.generateSuccessor(agentIndex, a)
                    v = max(v, value(child, nextAgent, nextDepth, alpha, beta))
                    if v > beta:
                        return v
                    alpha = max(alpha, v)
                return v

            v = float("inf")  # ghost: MIN
            for a in state.getLegalActions(agentIndex):
                child = state.generateSuccessor(agentIndex, a)
                v = min(v, value(child, nextAgent, nextDepth, alpha, beta))
                if v < alpha:
                    return v
                beta = min(beta, v)
            return v

        alpha = float("-inf")
        beta = float("inf")
        bestAction = None
        bestValue = float("-inf")
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1, 0, alpha, beta)
            if v > bestValue:
                bestValue = v
                bestAction = a
            alpha = max(alpha, v)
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
        def value(state, agentIndex, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            actions = state.getLegalActions(agentIndex)
            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == state.getNumAgents():
                nextAgent = 0
                nextDepth = depth + 1

            values = [value(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth)
              for a in actions]

            if agentIndex == 0:
                return max(values)
            return sum(values)/len(values)

        bestAction = None
        bestValue = float("-inf")
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1, 0)
            if v > bestValue:
                bestValue = v
                bestAction = a
        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <Subtracting per remaining pellets means that pacman is closer 
    to winning the game. When the penalty for each pellet is subtracted, this 
    makes a state with less food scores higher so the search will prefer moves
    that eat food. The penalty is large because being caught by a ghost will 
    end the game and will incur a loss. The 600 penalty is large so that the 
    search any state with a non-scared ghost as terrible and avoids it even 
    there is food nearby.>
    """
    position = currentGameState.getPacmanPosition()
    foodList = currentGameState.getFood().asList()
    ghostStates = currentGameState.getGhostStates()
    capsules = currentGameState.getCapsules()

    score = currentGameState.getScore()

    if foodList:
        nearestFood = min(manhattanDistance(position, n) for n in foodList)
        score += 1.0 / nearestFood + 1
    score -= 4 * len(foodList)
    score -= 20 * len(capsules)

    for ghost in ghostStates:
        d = manhattanDistance(position, ghost.getPosition())
        if ghost.scaredTimer > 0:
            score += 2.0 / (d + 1)
        elif d <= 1:
            score -= 600

    return score

# Abbreviation
better = betterEvaluationFunction
