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
    frontier = util.Stack()
    start_state = problem.getStartState()
    frontier.push((start_state, []))  # Push the start state and an empty path
    visited = set()  # To keep track of visited states

    while not frontier.isEmpty():
        state, path = frontier.pop()

        if problem.isGoalState(state):
            return path  # Return the path to the goal

        if state in visited:
            continue  # Skip already visited states 

        visited.add(state)  # Mark the state as visited

        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                new_path = path + [action]  # Create a new path including the action
                frontier.push((successor, new_path))  # Push the successor and the new path onto the stack

    return []  # Return an empty list if no solution is found

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    frontier = util.Queue()
    start = problem.getStartState()
    frontier.push((start, []))  # Push the start state and an empty path
    visited = {start}  # To keep track of visited states

    while not frontier.isEmpty():
        state, path = frontier.pop()

        if problem.isGoalState(state):
            return path  # Return the path to the goal

        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                visited.add(successor)  # Mark the successor as visited
                new_path = path + [action]  # Create a new path including the action
                frontier.push((successor, new_path))  # Push the successor and the new path onto the queue

    return []  # Return an empty list if no solution is found

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    
    frontier = util.PriorityQueue()
    start = problem.getStartState()
    frontier.push((start, [], 0), 0)  # Push the start state
    best_cost = {start: 0}  # To keep track of the best cost to reach each state

    while not frontier.isEmpty():
        state, path, cost = frontier.pop()

        if cost > best_cost.get(state, float('inf')):  # Skip if we have already found a better path to this state
            continue

        if problem.isGoalState(state):
            return path  # Return the path to the goal

        for successor, action, stepCost in problem.getSuccessors(state):
            new_cost = cost + stepCost

            if new_cost < best_cost.get(successor, float('inf')):
                best_cost[successor] = new_cost  # Update the best cost for this successor
                new_path = path + [action]  # Create a new path including the action
                frontier.push((successor, new_path, new_cost), new_cost)  # Push the successor and the new path onto the priority queue

    return []  # Return an empty list if no solution is found

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    
    frontier = util.PriorityQueue()
    start = problem.getStartState()
    frontier.push((start, [], 0), heuristic(start, problem))  # Push the start state
    best_cost = {start: 0}  # To keep track of the best cost

    while not frontier.isEmpty(): 
        state, path, cost = frontier.pop()

        if cost > best_cost.get(state, float('inf')):  # Skip if we have already found a better path to this state
            continue

        if problem.isGoalState(state):
            return path  # Return the path to the goal

        for successor, action, stepCost in problem.getSuccessors(state):
            new_cost = cost + stepCost
            
            if new_cost < best_cost.get(successor, float('inf')):
                best_cost[successor] = new_cost  # Update the best cost for this successor
                new_path = path + [action]  # Create a new path including the action
                priority = new_cost + heuristic(successor, problem)  # Calculate the priority based on cost and heuristic
                frontier.push((successor, new_path, new_cost), priority)  # Push the successor and the new path onto the priority queue

    return []  # Return an empty list if no solution is found

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
