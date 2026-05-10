# The problem (simplified)
# 1) Instead of 20 letters, only H and P are used. H = hydrophobic amino-acids, P = polar or hydrophilic amino-acids.
# 2) The conformation of the protein happens in 2D discrete space 
# NOTE: This problem is NP-complete 

# Instance of a problem:
# INPUT: 
#   Given a sequence of {H,P} of length n (e.g. PHHPHPPHP)
# ALGORITHM: 
#   Find a connected shape for the input on a 2D grid with coordinates in [-(n-1),(n-1)].
#   Starting at a pre-determined position, e.g., (0, 0)), which is non-crossing, 
#   and such that the number of “contacts”, i.e., the number of non-sequential
#   pairs of H’s for which the Euclidean distance of the positions is 1 is maximized (the
#   overall energy is the opposite of the number of contacts). 

from core.framework import Problem, State, Action, Heuristic
from enum import Enum

class ProteinFoldingState(State):
    def __init__(self, protein: str):
        self.protein = protein 
        self.n = len(protein)
        self.grid = {} # I shouldn't allocate a matrix array, but just an hashmap with occupied cells
        self.letter_index = 0

    def head(self):  
        # where is the head of the shape (the snake's head if we make the analogy)
        pass

     
class ProteinFoldingAction(Enum):
    # (x:row, y:col) 
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class ProteinFolding(Problem):
    def __init__(self, heuristic: Heuristic = None, ):
        self.heuristic = heuristic

    def initial(self) -> ProteinFoldingState:
        return self.initial_state 

    def result(self, s: ProteinFoldingState, a: ProteinFoldingAction) -> ProteinFoldingState: pass

    def action_cost(self, state: ProteinFoldingState, action: ProteinFoldingAction, state_prime: ProteinFoldingState) -> float: pass

    def is_tree_space(self) -> bool:
        return False 

    def is_goal(self, state: ProteinFoldingState) -> bool: pass

    def actions(self, state: ProteinFoldingState) -> list[ProteinFoldingAction]:
        # the agent can only go up, right, down, left
        # the agent can only go where he doesn't cross the shape 
        head_x, head_y = state.head()
        possible = []

        # The agent should write the letter H | P to the state.grid and then move

        
        pass 

    pass



heuristic = None
initial_state = ProteinFoldingState(())
problem = ProteinFolding(initial_state, heuristic)


# PHHPHPPHP -> n = 9 -> 2d grid in [-8, 8] which means that -8 <= x <= 8 and -8 <= y <= 8.
# Evaluate the image example
# [(0,1),(0,2)] -> sqrt((0-0)^2 + (1-2)^2) = sqrt(1) = 1 OK! but the H are adjacient (NOT OK!)
# [(0,1),(1,3)] -> sqrt((0-1)^2 + (1-3)^2) = sqrt(1+4) = sqrt(5) (not ok)
# [(0,1),(1,2)] -> sqrt((0-1)^2 + (1-2)^2) = sqrt(1+1) = sqrt(2) (not ok)
# [(0,2),(1,3)] -> sqrt((0-1)^2 + (2-3)^2) = sqrt(1+1) = 1,4142 ... (not ok)
# [(0,2),(1,2)] -> sqrt((0-1)^2 + (2-2)^2) = sqrt(1) = 1 (OK) and H are not adj (OK) -> OK
# [(1,3),(1,2)] -> sqrt((1-1)^2 + (3-2)^2) = sqrt(1) = 1 (OK) and H are not adj (OK) -> OK
# We have infact 2 "contacts" which means -2 energy 


