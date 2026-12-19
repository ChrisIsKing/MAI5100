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
    "*** YOUR CODE HERE ***"
    frontier = util.Stack()                             #using a stack for DFS
    frontier.push((problem.getStartState(), []))        #put start state on stack with an empty list to store actions
    nodesSearched = set()                               #the set of nodes I already searched 

    #if stack is not empty, pop the curent state and record path for how we got there
    while not frontier.isEmpty():
        state, actions = frontier.pop()       

        #if this is the goal state, retun list of actions that got us here (path) else continue and add this node to list of searched nodes
        if problem.isGoalState(state):
            return actions
        if state in nodesSearched:
            continue
        nodesSearched.add(state)

        #for all possible states we can go to next, check if it was already searhched, if not push it and its list of actions
        for nextState, action, stepCost in problem.getSuccessors(state):
            if nextState not in nodesSearched:
                newActions = actions + [action]  #to create a new list of ations instead of writting over the old one
                frontier.push((nextState, newActions))
    return []

#same algorithm for BFS except the frontire srtucture is a queue instead of a stack
def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    frontier = util.Queue()                             
    frontier.push((problem.getStartState(), []))        
    nodesSearched = set()                               

    #if stack is not empty, pop the curent state and record path for how we got there
    while not frontier.isEmpty():
        state, actions = frontier.pop()       

        #if this is the goal state, retun list of actions that got us here (path) else continue and add this node to list of searched nodes
        if problem.isGoalState(state):
            return actions
        if state in nodesSearched:
            continue
        nodesSearched.add(state)

        #for all possible states we can go to next, check if it was already searhched, if not push it and its list of actions
        for nextState, action, stepCost in problem.getSuccessors(state):
            if nextState not in nodesSearched:
                newActions = actions + [action]  #to create a new list of ations instead of writting over the old one
                frontier.push((nextState, newActions))
    return []

#UCS is the same as BFS except we add a cost to each step and use a priority queue instead of a simple queue
def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    frontier = util.PriorityQueue()                             
    frontier.push((problem.getStartState(), [], 0), 0)        #priority queue needs a cost to order priority so we add this to the BFS code
    nodesSearched = set()                           

    #loop to test for goal, mark nodes as searched,= and adding new states remain the same as BFS except we add cost to each node
    while not frontier.isEmpty():
        state, actions, cost = frontier.pop()       

        #if this is the goal state, retun list of actions that got us here (path) else continue and add this node to list of searched nodes
        if problem.isGoalState(state):
            return actions
        if state in nodesSearched:
            continue
        nodesSearched.add(state)

        #for all possible states we can go to next, check if it was already searhched, if not push it, its list of actions and cost
        for nextState, action, stepCost in problem.getSuccessors(state):
            if nextState not in nodesSearched:
                newActions = actions + [action]         #to create a new list of ations instead of writting over the old one
                newCost = cost + stepCost               #add the cost of the new step to the existing cost 
                frontier.push((nextState, newActions, newCost), newCost)
    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    frontier = util.PriorityQueue()                             
    frontier.push((problem.getStartState(), [], 0), heuristic(problem.getStartState(), problem))       #A* a;so needs a cost so we keep this from the UCS code, but we also add the heuristic value to get to each node
    nodesSearched = set()                               

    #loop to test for goal, mark node as searched, and adding new states remain the same as UCS
    while not frontier.isEmpty():
        state, actions, cost = frontier.pop()       

        #if this is the goal state, retun list of actions that got us here (path) else continue and add this node to list of searched nodes
        if problem.isGoalState(state):
            return actions
        if state in nodesSearched:
            continue
        nodesSearched.add(state)

        #for all possible states we can go to next, check if it was already searhched, if not push it and its list of actions
        for nextState, action, stepCost in problem.getSuccessors(state):
            if nextState not in nodesSearched:
                newActions = actions + [action]                                                                 #to create a new list of ations instead of writting over the old one
                newCost = cost + stepCost                                                                       #add the cost of the new step to the existing cost 
                frontier.push((nextState, newActions, newCost), newCost + heuristic(nextState, problem))        #priority is cost so far plus estimated hueristic value cost to next node so we add hueristic value here too
    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
