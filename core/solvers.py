from core.framework import SearchSolver, Problem
from core.frontiers import FrontierQueue, FrontierStack, FrontierMinFCost

class BreadthFirstSearchSolver(SearchSolver):
    def __init__(self):
        super().__init__(FrontierQueue())

class DepthFirstSearchSolver(SearchSolver):
    def __init__(self):
        super().__init__(FrontierStack())

class AStarSearchSolver(SearchSolver):
    def __init__(self, problem: Problem):
        super().__init__(FrontierMinFCost(problem))