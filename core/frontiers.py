from core.framework import Frontier, Node, State, Problem
from  collections import deque
from itertools import count
import heapq


# Uses a Queue data structure
class FrontierQueue(Frontier):
    def __init__(self):
        self.queue= deque() # queue 
        self.states = set()

    def add(self, node: Node):
        self.queue.appendleft(node)
        self.states.add(node.state)

    def pop(self) -> Node:
        node = self.queue.pop()
        self.states.remove(node.state)
        return node

    def is_empty(self) -> bool:
        return len(self.queue) == 0
    
    def includes_state(self, state: State) -> bool:
        return state in self.states

# Uses a Stack data structure
class FrontierStack(Frontier):
    def __init__(self):
        self.stack = []
        self.states = set()

    def add(self, node: Node):
        self.stack.append(node)
        self.states.add(node.state)

    def pop(self) -> Node:
        node = self.stack.pop()
        self.states.remove(node.state)
        return node

    def is_empty(self) -> bool:
        return len(self.stack) == 0
    
    def includes_state(self, state: State) -> bool:
        return state in self.states

class FrontierMinGCost(Frontier): pass 
class FrontierMinHCost(Frontier): pass

class FrontierMinFCost(Frontier): 
    def __init__(self, problem: Problem):
        self.problem = problem
        self.heap = []
        self.counter = count() 
        self.best_g = {}

    def add(self, node: Node):
        state = node.state
        g = node.g()
        f = g + self.problem.h(state) 

        # Nothing better than previous g
        if state in self.best_g and self.best_g[state] <= g:
            return 

        self.best_g[state] = g

        heapq.heappush(self.heap, 
            (f, next(self.counter), node)) # Design choice: without the self.counter if two nodes have the same f, heapq will try to compare the node obj (failing)

    def pop(self) -> Node:
        f, _, node = heapq.heappop(self.heap)
        return node

    def is_empty(self) -> bool:
        return len(self.heap) == 0
    
    def includes_state(self, state: State) -> bool:
        return state in self.best_g
