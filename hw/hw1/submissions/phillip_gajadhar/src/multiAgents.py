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


import random

import util
from game import Agent, Directions
from pacman import GameState
from util import manhattanDistance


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

        # Encourage moving towards food
        foodList = newFood.asList()
        if foodList:
            closestFoodDistance = min(manhattanDistance(newPos, food) for food in foodList)
            score += 8 / (closestFoodDistance + 1)

        # Avoid nearby ghosts that are not scared
        for ghost, scaredTime in zip(newGhostStates, newScaredTimes):
            ghostDistance = manhattanDistance(newPos, ghost.getPosition())
            if scaredTime == 0 and ghostDistance <= 1:
                score -= 100

        # Discourage standing still; encourage movement
        if action == Directions.STOP:
            score -= 2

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

        def minimax(state, agentIndex, depth):
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            # A round ends when control returns to Pacman.
            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth
            bestScore = None
            bestAction = Directions.STOP

            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                score, _ = minimax(successor, nextAgent, nextDepth)
                if (bestScore is None or
                        (agentIndex == 0 and score > bestScore) or
                        (agentIndex != 0 and score < bestScore)):
                    bestScore = score
                    bestAction = action

            return bestScore, bestAction

        _, action = minimax(gameState, self.index, 0)
        return action

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        numAgents = gameState.getNumAgents()

        def alphaBeta(state, agentIndex, depth, alpha, beta):
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth
            maximizing = agentIndex == 0
            bestScore = float('-inf') if maximizing else float('inf')
            bestAction = actions[0]

            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                score, _ = alphaBeta(successor, nextAgent, nextDepth, alpha, beta)

                # Q3 keeps exploring when the score equals the bound.
                if maximizing:
                    if score > bestScore:
                        bestScore, bestAction = score, action
                    if bestScore > beta:
                        break
                    alpha = max(alpha, bestScore)
                else:
                    if score < bestScore:
                        bestScore, bestAction = score, action
                    if bestScore < alpha:
                        break
                    beta = min(beta, bestScore)

            return bestScore, bestAction

        _, action = alphaBeta(gameState, self.index, 0, float('-inf'), float('inf'))
        return action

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
        numAgents = gameState.getNumAgents()

        def expectimax(state, agentIndex, depth):
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            # Count a full round when the turn returns to Pacman.
            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth
            scores = []
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                score, _ = expectimax(successor, nextAgent, nextDepth)
                scores.append(score)

            if agentIndex == 0:
                bestScore = max(scores)
                return bestScore, actions[scores.index(bestScore)]

            # Each legal ghost move has equal probability.
            return sum(scores) / len(scores), None

        _, action = expectimax(gameState, self.index, 0)
        return action

def betterEvaluationFunction(currentGameState: GameState):
    """
    Reward progress toward clearing the board and approaching nearby food.
    Avoid active ghosts and pursue scared ghosts while there is time to reach them.
    """
    score = currentGameState.getScore()
    if currentGameState.isWin() or currentGameState.isLose():
        return score

    position = currentGameState.getPacmanPosition()
    food = currentGameState.getFood().asList()
    score -= 4 * len(food)
    score -= 15 * len(currentGameState.getCapsules())
    if food:
        closestFood = min(manhattanDistance(position, pellet) for pellet in food)
        score += 10 / (closestFood + 1)

    for ghost in currentGameState.getGhostStates():
        distance = manhattanDistance(position, ghost.getPosition())
        if ghost.scaredTimer > distance:
            score += 20 / (distance + 1)
        elif ghost.scaredTimer == 0 and distance <= 1:
            score -= 100

    return score

# Abbreviation
better = betterEvaluationFunction
