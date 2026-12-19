# search.py
# ---------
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


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    # Use a stack so we go deep first - last in, first out
    stack = util.Stack()
    # Keep track of where we have been so we dont loop forever
    visited = set()
    # Start with the start state and no actions yet
    stack.push((problem.getStartState(), []))

    while not stack.isEmpty():
        state, actions = stack.pop()

        # If this is the goal, return the actions to get here
        if problem.isGoalState(state):
            return actions 

        # Only expand this state if we have not seen it before
        if state not in visited:
            visited.add(state)
            # Look at all neighbours and push them onto the stack
            for nextState, action, cost in problem.getSuccessors(state):
                stack.push((nextState,actions + [action]))

    return[]


    

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    # use a queue so we go wide first
    queue = util.Queue()
    # keep track of where we have been
    visited = set()
    # start with the start state and no actions 
    queue.push((problem.getStartState(),[]))

    while not queue.isEmpty():
        state, actions = queue.pop()
        # if this is the goal, return the actions to get here
        if problem.isGoalState(state):
            return actions

        #only expand this state if we have nnt seen it before
        if state not in visited:
            visited.add(state)
            #look at all neighbours and push them onto the queue
            for nextState, action, cost in problem.getSuccessors(state):
                queue.push((nextState, actions + [action]))

    return []
    

def uniformCostSearch(problem: SearchProblem):
    #priority queue: cheapest path always comes out first
    from util import PriorityQueue
    pq = PriorityQueue()

    #start with no actions take and cost 0
    start = problem.getStartState()
    # each item in the queue is(state, action, cost)
    pq.push ((start, [], 0), 0)

    #keep track of states expanded so no looping occurs
    visited = set()

    while not pq.isEmpty():
        #get the cheapest path so far
        state, actions, cost = pq.pop()

        # if goal reached, done, no return actions that got us here
        if problem.isGoalState(state):
            return actions
        
        #skip if already expanded with a cheaper or equal cost
        if state in visited:
            continue
        visited.add(state)

        # look at all others from this state
        for sucessor, action, stepCost in problem.getSuccessors(state):
            if sucessor not in visited:
                newAction = actions + [action]

        # add this step's cost to the total cost so far
                newCost = cost + stepCost 

        #push this new cost as priority, so cheaper paths get expanded first
                pq.push((sucessor, newAction, newCost), newCost)
    
    # queue is empty and goal never hit or no solution founf
    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    pq = util.PriorityQueue()
    start = problem.getStartState()

    # (state, path, cost-so-far)
    pq.push((start, [] , 0), 0 + heuristic(start, problem))
    # best cost we have seen to each state
    bestCost = {}

    while not pq.isEmpty():
        state, path, costSoFar = pq.pop()

        # If we have already found a cheaper way to this state, skip it
        if state in bestCost and bestCost[state] <= costSoFar:
            continue
        bestCost[state] = costSoFar

        if problem.isGoalState(state):
            return path

        for successor, action, stepCost in problem.getSuccessors(state):
            newCost = costSoFar + stepCost
            newPath = path + [action]
            priority = newCost + heuristic(successor, problem)
            pq.push((successor, newPath, newCost), priority)


    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
