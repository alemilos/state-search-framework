from abc import ABC, abstractmethod

# Abstract
class Action(ABC):
    pass

# Abstract
class State(ABC):
    @abstractmethod
    def __eq__(self, other) -> bool: pass

    @abstractmethod
    def __hash__(self) -> int: pass


class Node:
    def __init__(self, state: State, parent: "Node" = None, action: Action = None, cost: float = 0.0):
        self.parent = parent
        self.state = state
        self.action = action # The action that led to this node 
        self.path_cost = cost # The accumulated path cost from the root

    def compute_plan(self) -> list[Action]:
        plan = [] 
        node = self
        while node.parent is not None:
            plan.append(node.action)
            node = node.parent

        return list(reversed(plan))

    def g(self) -> float:
        return self.path_cost 

# Abstract
class Frontier(ABC):
    @abstractmethod
    def add(self, n: Node): pass

    @abstractmethod
    def pop(self) -> Node: pass

    @abstractmethod
    def is_empty(self) -> bool: pass

    @abstractmethod
    def includes_state(self, state: State) -> bool: pass

# Abstract
class Heuristic(ABC):
    @abstractmethod
    def __call__(self, state: State) -> float:
        pass

# Abstract
class Problem(ABC):
    @abstractmethod # The initial state
    def initial(self) -> State: pass

    @abstractmethod
    def result(self, s: State, a: Action) -> State: pass

    @abstractmethod 
    def action_cost(self, state: State, action: Action, state_prime: State) -> float: pass
    
    @abstractmethod # Are we exploring a graph or a tree (if we can reach any state from different paths, it's just a graph) 
    def is_tree_space(self) -> bool: pass

    @abstractmethod # Is this the goal state ? 
    def is_goal(self, state: State) -> bool: pass

    @abstractmethod # What are the possible actions from a given state ?
    def actions(self, state: State) -> list[Action]: pass

    # Estimated distance from goal 
    def h(self, state: State) -> float:
        if self.heuristic is None:
            return 0

        return self.heuristic(state) 


class SearchSolver:
    def __init__(self, frontier: Frontier):
        self.frontier = frontier

    def solve(self, problem: Problem) -> list[Action]:
        root_state = problem.initial()
        root_node = Node(state=root_state) 
        self.frontier.add(root_node)

        explored = set()  
        is_tree = problem.is_tree_space()

        while not self.frontier.is_empty():
            node = self.frontier.pop() # Oldest node
            state = node.state

            if problem.is_goal(state): # Solution found 
                return node.compute_plan()
            
            if not is_tree: # We are in a graph, so we must save the explored state (trees don't require this)
                explored.add(state)

            for action in problem.actions(state): 
                child_state = problem.result(state, action)
                step_cost = problem.action_cost(state, action, child_state)
                child_node = Node(state=child_state, parent=node, action=action, cost=node.path_cost + step_cost)

                if not is_tree:
                    included = self.frontier.includes_state(child_state)

                    if child_state not in explored and not included:
                        self.frontier.add(child_node)

                    # We should also check if there is any node on the frontier whose cost is less than child_node.g()
                    # But this should be uniform cost search I think 
                else:
                    self.frontier.add(child_node)

        return None