# p1_Search.py
# ---------
# Based on search.py from the UC Berkeley Pacman AI Projects.
# Original authors: John DeNero, Dan Klein, Brad Miller, Nick Hay, Pieter Abbeel.
# Original project link: http://ai.berkeley.edu
#
# Modifications for UCI EECS 118 by Mahmoud Elfar, 2025.
# This version includes changes to <TBD>.
#
# Licensing: You may use or extend this file for educational purposes
# provided that (1) solutions are not distributed or published,
# (2) this notice is retained, and (3) clear attribution to UC Berkeley is kept.


"""
In p1_Search.py, you will implement generic search algorithms which are called by
Pacman agents (in p1_SearchAgents.py).
"""

import util
from game import Directions
from typing import List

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




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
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
    from util import Stack
    # frontier stores node tuples (state, path, cost)
    frontier = Stack()
    start_state = problem.getStartState()
    frontier.push((start_state, [], 0)) # empty path, zero cost

    # stored expanded (prevent repeats)
    explored = set()

    while not frontier.isEmpty():
        # pop deepest node
        state, path, cost = frontier.pop()

        # if goal, return path
        if problem.isGoalState(state):
            return path
        
        # if state not explored, expand
        if state not in explored:
            explored.add(state)

            # expand successors and push onto stack
            for successor, action, step_cost in problem.getSuccessors(state):
                new_state = successor
                new_path = path + [action] # new action
                new_cost = cost + step_cost # new cost
                frontier.push((new_state, new_path, new_cost))

    # invalid maze
    return []
    
                    

def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    # util.raiseNotDefined()
    from util import Queue
    
    # Queue is used in bfs
    frontier = Queue()
    start_state = problem.getStartState()

    # Each node is a tuple of (state, path) since unweighted graphs are being used
    frontier.push((start_state, []))

    # Set to store the expanded nodes
    explored_set = set()

    # While the set of nodes to be explored is not empty
    while not frontier.isEmpty():
        # Get the first node
        state, path = frontier.pop()

        # Goal test: if the current node is the goal, return the path to it
        if problem.isGoalState(state):
            return path
        
        # if the current node has not been explored, add it to set to prevent repeats
        if state not in explored_set:
            explored_set.add(state)

            for successor, action, step_cost in problem.getSuccessors(state):
                new_state = successor
                new_path = path + [action]
                frontier.push((new_state, new_path))
    

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    from util import PriorityQueue
    
    frontier=PriorityQueue()
    start_state= problem.getStartState()
    # state path cost, prio
    frontier.push((start_state,[],0),0)
    explored_set ={}
    while not frontier.isEmpty():
        state,pathTracker,costTracker=frontier.pop()
        if state in explored_set and explored_set[state] <=costTracker:
            continue
        explored_set[state]=costTracker
        if problem.isGoalState(state):
            return pathTracker
        for successor,path,cost in problem.getSuccessors(state):
            newCost=costTracker+cost
            newPath=pathTracker+[path]
            frontier.push((successor,newPath,newCost),newCost) 
    util.raiseNotDefined()


def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    from util import PriorityQueue

    start = problem.getStartState()
    frontier = PriorityQueue()

    # each item is (state, path, cost_so_far)
    frontier.push((start, [], 0), heuristic(start, problem))

    # best_cost[state] stores the lowest known cost
    best_cost = {start: 0}

    while not frontier.isEmpty():
        state, path, cost_so_far = frontier.pop()

        # if a cheaper path to state exists, skip this one
        if cost_so_far > best_cost.get(state, float('inf')):
            continue

        # if goal is reached, return path
        if problem.isGoalState(state):
            return path

        # expand successors
        for successor, action, step_cost in problem.getSuccessors(state):
            new_cost = cost_so_far + step_cost
            new_path = path + [action]

            if new_cost < best_cost.get(successor, float('inf')):
                best_cost[successor] = new_cost
                priority = new_cost + heuristic(successor, problem)
                frontier.push((successor, new_path, new_cost), priority)

    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
