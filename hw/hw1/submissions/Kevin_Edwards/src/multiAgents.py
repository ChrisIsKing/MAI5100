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


from collections import deque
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
        """Score one possible move using food and ghost distances."""
        successor = currentGameState.generatePacmanSuccessor(action)
        if successor.isWin():
            return float("inf")
        if successor.isLose():
            return float("-inf")

        position = successor.getPacmanPosition()
        score = successor.getScore()

        # Eating a pellet already earns 10 points. Give a smaller bonus
        # for getting closer to the next one.
        food = successor.getFood().asList()
        if food:
            nearestFood = min(manhattanDistance(position, dot) for dot in food)
            score += 5 / (nearestFood + 1)

        for ghost in successor.getGhostStates():
            distance = manhattanDistance(position, ghost.getPosition())
            if ghost.scaredTimer > distance:
                score += 12 / (distance + 1)
            elif ghost.scaredTimer <= 1:
                # A ghost one step away could catch Pacman on its turn.
                if distance <= 1:
                    score -= 100
                elif distance <= 2:
                    score -= 3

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
        def minimax(state, agent, depth):
            """Return the best score and action for the agent whose turn it is."""
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            # A round ends when the turn comes back to Pacman.
            nextAgent = (agent + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth

            # Pacman maximizes the score. Each ghost minimizes it.
            choose = max if agent == 0 else min

            def actionScore(action):
                successor = state.generateSuccessor(agent, action)
                score, _ = minimax(successor, nextAgent, nextDepth)
                return score

            # Evaluate each move once and keep the first move in a tie.
            scores = [(actionScore(action), action) for action in actions]
            return choose(scores, key=lambda pair: pair[0])

        _, bestAction = minimax(gameState, 0, 0)
        return bestAction


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        def search(state, agent, depth, alpha, beta):
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            # Count a full round only when Pacman gets the next turn.
            nextAgent = (agent + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth
            maximizing = agent == 0
            bestScore = float("-inf") if maximizing else float("inf")
            bestAction = actions[0]

            # Generate moves one at a time so we can skip pruned branches.
            for action in actions:
                successor = state.generateSuccessor(agent, action)
                score, _ = search(successor, nextAgent, nextDepth, alpha, beta)

                # Q3 requires exploring ties, so both cutoffs are strict.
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

        _, bestAction = search(gameState, 0, 0, float("-inf"), float("inf"))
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
        def expectimax(state, agent, depth):
            if depth >= self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state), Directions.STOP

            actions = state.getLegalActions(agent)
            if not actions:
                return self.evaluationFunction(state), Directions.STOP

            # A round ends after Pacman and all ghosts have moved.
            nextAgent = (agent + 1) % state.getNumAgents()
            nextDepth = depth + 1 if nextAgent == 0 else depth

            scores = []
            for action in actions:
                successor = state.generateSuccessor(agent, action)
                score, _ = expectimax(successor, nextAgent, nextDepth)
                scores.append(score)

            if agent == 0:
                # Pacman chooses the move with the highest expected score.
                bestScore = max(scores)
                return bestScore, actions[scores.index(bestScore)]

            # Each ghost move is equally likely, so average all outcomes.
            return sum(scores) / len(scores), None

        _, bestAction = expectimax(gameState, 0, 0)
        return bestAction


def betterEvaluationFunction(currentGameState: GameState):
    """Reward progress toward food, power capsules and edible ghosts.

    Use a breadth-first search to measure walking distance around walls.
    A capsule is most useful when no ghost is currently edible.
    """
    score = currentGameState.getScore()
    if currentGameState.isWin() or currentGameState.isLose():
        return score

    position = currentGameState.getPacmanPosition()
    food = currentGameState.getFood()
    capsules = currentGameState.getCapsules()
    walls = currentGameState.getWalls()

    # Search one step at a time until we reach the closest target.
    def nearestDistance(targets):
        queue = deque([(position, 0)])
        visited = {position}
        while queue:
            (x, y), distance = queue.popleft()
            if (x, y) in targets:
                return distance
            for step in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if step not in visited and not walls[step[0]][step[1]]:
                    visited.add(step)
                    queue.append((step, distance + 1))
        return 0

    # Reward eating capsules and give a small bonus for nearby food.
    score -= 30 * len(capsules)
    score += 8 / (1 + nearestDistance(set(food.asList())))

    edible = set()
    for ghost in currentGameState.getGhostStates():
        ghostPos = ghost.getPosition()
        distance = manhattanDistance(position, ghostPos)
        if ghost.scaredTimer > distance:
            edible.add(util.nearestPoint(ghostPos))
        elif ghost.scaredTimer <= 1 and distance <= 2:
            score -= 80 if distance <= 1 else 8

    # Prefer catching a scared ghost before using another capsule.
    if edible:
        score += 60 - 6 * nearestDistance(edible)
    elif capsules:
        score += 70 - 4 * nearestDistance(capsules)

    return score

# Abbreviation
better = betterEvaluationFunction
