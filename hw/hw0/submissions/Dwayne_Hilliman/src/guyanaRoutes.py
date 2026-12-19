# guyanaRoutes.py
# ---------------
# MAI 5100 HW0, Part C: route planning on the Guyana road network.
#
# You will reuse the search algorithms you wrote in search.py on a real-world
# problem that has nothing to do with Pacman. Fill in every section marked
# "*** YOUR CODE HERE ***".

import math
import os
import time

import search
import util

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "guyana_roads.txt")
EARTH_RADIUS_KM = 6371.0


class RoadMap:
    """
    Reads the road network from data/guyana_roads.txt.

    Attributes:
      coords: dict mapping town name -> (latitude, longitude)
      roads:  dict mapping town name -> list of (neighbor, km, hours, is_ferry)
    Roads are two-way, so every road appears in both towns' lists.
    """

    def __init__(self, path=DATA_FILE):
        self.coords = {}
        self.roads = {}
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                kind, rest = line.split(" ", 1)
                fields = [x.strip() for x in rest.split("|")]
                if kind == "TOWN":
                    name, lat, lon = fields
                    self.coords[name] = (float(lat), float(lon))
                    self.roads.setdefault(name, [])
                elif kind == "ROAD":
                    a, b, km, hours, ferry = fields
                    is_ferry = ferry.lower() == "yes"
                    self.roads.setdefault(a, []).append((b, float(km), float(hours), is_ferry))
                    self.roads.setdefault(b, []).append((a, float(km), float(hours), is_ferry))

    def towns(self):
        return sorted(self.coords)


def haversineKm(coord1, coord2):
    """Great-circle (straight-line) distance in km between two (lat, lon) points."""
    lat1, lon1 = map(math.radians, coord1)
    lat2, lon2 = map(math.radians, coord2)
    a = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a)) 

class GuyanaRouteProblem(search.SearchProblem):
    """
    Find a route between two towns.

    A state is simply a town name (a string). An action is the name of the
    neighboring town you drive to next, so a solution is the list of towns
    visited after the start, ending at the goal.

    costMode controls the step cost of each road:
      "km"    : the road distance in kilometres
      "hours" : the estimated travel time in hours (ferries are slow!)
    """

    def __init__(self, roadMap, start, goal, costMode="km", networkFile="guyana_roads.txt" ):
        if start not in roadMap.coords or goal not in roadMap.coords:
            raise ValueError("Unknown town: %s or %s" % (start, goal))
        if costMode not in ("km", "hours"):
            raise ValueError("costMode must be 'km' or 'hours'")
        self.roadMap = roadMap
        self.start = start
        self.goal = goal
        self.costMode = costMode
        self._expanded = 0  # do not change; used for analysis and grading

    def getStartState(self):
        return self.start

    def isGoalState(self, state):
        return state == self.goal

    def getSuccessors(self, state):
        """
        Return a list of (successor, action, stepCost) triples, one per road
        leaving `state`. The action is the successor town's name. The step
        cost depends on self.costMode.
        """
        self._expanded += 1  # do not change
        #Creates an empty list to store next door locations found
        successors = []
        # loop checking all roads connected to current location and chooses the right path as per cost and builds a list of locations to visit next.
        for neighbor, km, hours, is_ferry in self.roadMap.roads.get(state, []):
            step_cost = km if self.costMode == "km" else hours
            successors.append((neighbor, neighbor, step_cost))
        return successors #return list of valid locations to visit next 

    def getCostOfActions(self, actions):
        """
        Total cost of following `actions` (a list of town names) from the start.
        Return 999999 if any step is not a road.
        """
        if actions is None:
            return 999999

        current = self.getStartState()
        total_cost = 0.0
        for next_town in actions:
            road = False
            for neighbor, km, hours, is_ferry in self.roadMap.roads.get(current, []):
                if neighbor == next_town:
                    total_cost += km if self.costMode == "km" else hours
                    current = neighbor
                    road = True
                    break
            if not road:
                return 999999

        return total_cost

def straightLineHeuristic(state, problem):
    """
    An admissible heuristic for costMode == "km": the straight-line
    (great-circle) distance from `state` to the goal. Use haversineKm and
    problem.roadMap.coords.

    For costMode == "hours" you must still return an admissible estimate.
    Think about the fastest any vehicle could possibly travel in this network,
    and justify your choice in your written answers.
    """
    # A check to ensure that the heuristic is measured km to assure optimality 
    """
    This block of code will now be moved to bottom after the distance is 
    calculated and will now return the actual distance which is alredy in km
        if problem.costMode != "km":
        return 0.0
     """
    # Looks up the longitude and latitude of present location and intended destination
    lat1, lon1 = problem.roadMap.coords[state]
    lat2, lon2 = problem.roadMap.coords[problem.goal]

    R = 6371.0  # Earth's mean radius in km
    # converts degrees to radians measurment 
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    #calculation of sphere distance considering the earth's mean radius 
    a = (math.sin(dphi / 2.0) ** 2 +
         math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2.0) ** 2)
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))

    Km_distance = R * c
# standard check to ensure cost measured by km distance so the heuristic will be in the similar unit of km when finding shortest path
    if problem.costMode == "km":
        return Km_distance
    # check to see if cost is measured by hours (time)
    elif problem.costMode == "hours":
        # Return maximum speed using distance/maximum speed formula 
              return Km_distance / 71.71


def runExperiment(start, goal, costMode="km"):
    """
    Compare search algorithms on one query. Prints a table of solution cost,
    number of nodes expanded, and runtime. Use the output in your Part C
    write-up. You do not need to modify this function.
    """
    roadMap = RoadMap()
    algorithms = [
        ("BFS", lambda p: search.breadthFirstSearch(p)),
        ("DFS", lambda p: search.depthFirstSearch(p)),
        ("UCS", lambda p: search.uniformCostSearch(p)),
        ("Greedy", lambda p: greedySearch(p, straightLineHeuristic)),
        ("A*", lambda p: search.aStarSearch(p, straightLineHeuristic)),
    ]
    print("%s -> %s (cost in %s)" % (start, goal, costMode))
    print("%-8s %10s %10s %10s  %s" % ("Alg", "Cost", "Expanded", "ms", "Route"))
    for name, alg in algorithms:
        problem = GuyanaRouteProblem(roadMap, start, goal, costMode)
        t0 = time.perf_counter()
        path = alg(problem)
        ms = (time.perf_counter() - t0) * 1000
        cost = problem.getCostOfActions(path)
        print("%-8s %10.1f %10d %10.2f  %s" % (name, cost, problem._expanded, ms, " -> ".join([start] + path)))


def greedySearch(problem, heuristic):
    """
    Greedy best-first search: always expand the node with the lowest h(n).
    Graph search (keep a set of expanded states).
    """
    frontier = util.PriorityQueue()
    start = problem.getStartState()
    frontier.push((start, []), heuristic(start, problem))
    visited = set()

    while not frontier.isEmpty():
        state, actions = frontier.pop()

        if problem.isGoalState(state):
            return actions

        if state not in visited:
            visited.add(state)
            for successor, action, stepCost in problem.getSuccessors(state):
                if successor not in visited:
                   # h_val = heuristic(successor, problem)
                    #frontier.push((successor, actions + [action]), h_val)
                    frontier.push((successor, actions + [action]), heuristic(successor, problem))

    return []


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        runExperiment(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "km")
    else:
        runExperiment("Georgetown", "Lethem", "km")
