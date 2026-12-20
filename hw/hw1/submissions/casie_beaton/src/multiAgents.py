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

        "*** YOUR CODE HERE ***"
        #base score already includes +10 per food eaten and -1 per move
        score = successorGameState.getScore()

        #get distance to closest food and add a bonus for being closer to food
        foodList = newFood.asList()      #(x, y) of every food pellet left
        closestFood = None
        foodBonus = 0
        if foodList:                     
            closestFood = min(manhattanDistance(newPos, food) for food in foodList) #if empty when the last pellet is eaten then min would crash
            foodBonus = 1.0 / closestFood    #closer food means bigger bonus

        total = score + foodBonus

        #for debugging
        #print(f"{action:<6} pos={newPos} score={score} closestFood={closestFood} "
        #    f"foodBonus={foodBonus:.2f} total={total:.2f}")

        #get distance to closest ghost and add a penalty for being closer to ghosts
        closestGhost = float('inf')
        ghostPenalty = 0
        if newGhostStates:                   
            for ghost in (newGhostStates):
                ghostDistance = manhattanDistance(newPos, ghost.getPosition())
                if ghostDistance < closestGhost:
                    closestGhost = ghostDistance
            if closestGhost <= 1:            #then the ghost could catch us on its next move
                ghostPenalty = 500           #if it does the penalty is high as an incentive to avoid this state at all costs

        total = score + foodBonus - ghostPenalty 

        #for debugging
        #print(f"{action:<6} pos={newPos} score={score} foodBonus={foodBonus:.2f} "
        #    f"closestGhost={closestGhost} ghostPenalty={ghostPenalty:.2f} total={total:.2f}")
        
        #get distance to each ghost. chase it if it's scared but avoid it if it isn't
        closestGhost = float('inf') #closest dangerous ghost (not scared)
        ghostPenalty = 0
        scaredBonus = 0
        for ghost in newGhostStates:
            ghostDistance = manhattanDistance(newPos, ghost.getPosition())
            if ghost.scaredTimer > ghostDistance:      #scared long enough for us to reach it
                scaredBonus += 100 / ghostDistance     #closer scared ghost means bigger bonus
            elif ghostDistance < closestGhost:         #not scared
                closestGhost = ghostDistance
        if closestGhost <= 1: #the ghost could catch us on its next move
            ghostPenalty = 500

        total = score + foodBonus + scaredBonus - ghostPenalty

        #for debugging
        #print(f"{action:<6} pos={newPos} score={score} foodBonus={foodBonus:.2f} "
        #      f"closestGhost={closestGhost} ghostPenalty={ghostPenalty:.2f} "
        #      f"scaredBonus={scaredBonus:.2f} total={total:.2f}")

        #standing still
        stopPenalty = 0 #standing still is a bad idea so add a penalty for it
        if action == Directions.STOP:
            stopPenalty = 5

        total = score + foodBonus + scaredBonus - ghostPenalty - stopPenalty

        #for debugging
        #print(f"{action:<6} pos={newPos} score={score} foodBonus={foodBonus:.2f} "
        #      f"closestGhost={closestGhost} ghostPenalty={ghostPenalty:.2f} "
        #      f"scaredBonus={scaredBonus:.2f} stopPenalty={stopPenalty} total={total:.2f}")

        
        return total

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

        def value(state, agent, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state)
            nextAgent = (agent + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth   #one ply means everyone moves once
            vals = [value(state.generateSuccessor(agent, a), nextAgent, nextDepth) for a in actions]
            return max(vals) if agent == 0 else min(vals)

        best, bestAction = float('-inf'), None
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1 % numAgents, 1 if numAgents == 1 else 0)
            if v > best:
                best, bestAction = v, a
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
        numAgents = gameState.getNumAgents()

        def value(state, agent, depth, alpha, beta):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state)
            nextAgent = (agent + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth
            if agent == 0:                                   #MAX
                v = float('-inf')
                for a in actions:
                    v = max(v, value(state.generateSuccessor(agent, a), nextAgent, nextDepth, alpha, beta))
                    if v > beta:                             #strict si it never prune on equality
                        return v
                    alpha = max(alpha, v)
                return v
            v = float('inf')                                 #MIN (each ghost)
            for a in actions:
                v = min(v, value(state.generateSuccessor(agent, a), nextAgent, nextDepth, alpha, beta))
                if v < alpha:
                    return v
                beta = min(beta, v)
            return v

        #the root is a MAX node so update alpha between children so later ones can be pruned.
        alpha, beta = float('-inf'), float('inf')
        best, bestAction = float('-inf'), None
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1 % numAgents, 1 if numAgents == 1 else 0, alpha, beta)
            if v > best:
                best, bestAction = v, a
            alpha = max(alpha, best)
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
        numAgents = gameState.getNumAgents()

        def value(state, agent, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state)
            nextAgent = (agent + 1) % numAgents
            nextDepth = depth + 1 if nextAgent == 0 else depth
            vals = [value(state.generateSuccessor(agent, a), nextAgent, nextDepth) for a in actions]
            if agent == 0:
                return max(vals)
            return sum(vals) / len(vals)        #chance node (ghosts) return the average of all children

        best, bestAction = float('-inf'), None
        for a in gameState.getLegalActions(0):
            v = value(gameState.generateSuccessor(0, a), 1 % numAgents, 1 if numAgents == 1 else 0)
            if v > best:
                best, bestAction = v, a
        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"
    if currentGameState.isWin():
        return 1e6 + currentGameState.getScore()
    if currentGameState.isLose():
        return -1e6 + currentGameState.getScore()
    pos = currentGameState.getPacmanPosition()
    food = currentGameState.getFood().asList()
    capsules = currentGameState.getCapsules()
    score = currentGameState.getScore()

    if food:
        score += 10.0 / (min(manhattanDistance(pos, f) for f in food) + 1)
    score -= 4 * len(food)
    score -= 20 * len(capsules)

    for ghost in currentGameState.getGhostStates():
        d = manhattanDistance(pos, ghost.getPosition())
        if ghost.scaredTimer > d:
            score += 200.0 / (d + 1)
        elif ghost.scaredTimer == 0 and d <= 1:
            score -= 500
    return score

# Abbreviation
better = betterEvaluationFunction
