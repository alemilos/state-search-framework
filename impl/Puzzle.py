from enum import Enum 
from core.framework import Problem, State, Heuristic 
from core.solvers import BreadthFirstSearchSolver, DepthFirstSearchSolver, AStarSearchSolver

BOARD_X = 3
BOARD_Y = 3

class PuzzleState(State): 
    def __init__(self, board: tuple):
        self.board_cols = BOARD_X
        self.board_rows = BOARD_Y

        self.check_board(board)
        self.board = board
    
    def check_board(self, board: tuple):
        board_len = self.board_cols * self.board_rows

        if len(board) != board_len:
            raise ValueError(f"valid boards have length {board_len}")

        expected = set(range(board_len))
        if set(board) != expected:
            raise ValueError(f"Board must contain numbers 0..{board_len - 1}")
    
    def empty_index(self):
        return self.board.index(0)
    
    def empty_position(self):
        idx = self.empty_index()
        return divmod(idx, self.board_cols)

    def __eq__(self, other):
        return isinstance(other, PuzzleState) and self.board == other.board

    def __hash__(self):
        return hash(self.board) 

    def __repr__(self):
        return f"PuzzleState({self.board})" 


class PuzzleAction(Enum):
    # (x:row, y:col) 
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class Puzzle(Problem): 
    goal = PuzzleState((
        0,1,2,
        3,4,5,
        6,7,8,
    ))

    def __init__(self, initial_state: PuzzleState, heuristic: Heuristic = None):
        self.initial_state = initial_state
        self.heuristic = heuristic
    
    def initial(self):
        return self.initial_state
    
    def is_goal(self, state: PuzzleState):
        return state == self.goal 
    
    def actions(self, state: PuzzleState):
        row, col = state.empty_position()
        possible = []

        if row > 0: possible.append(PuzzleAction.UP)
        if row < state.board_rows - 1: possible.append(PuzzleAction.DOWN)
        if col > 0: possible.append(PuzzleAction.LEFT)
        if col < state.board_cols - 1: possible.append(PuzzleAction.RIGHT)

        return possible
    
    def result(self, state: PuzzleState, action: PuzzleAction):
        row, col = state.empty_position() 
        dx, dy = action.value

        new_row = row + dy
        new_col = col + dx

        old_idx = row * state.board_cols + col
        new_idx = new_row * state.board_cols + new_col

        board = list(state.board)

        board[old_idx], board[new_idx] = board[new_idx], board[old_idx] # swap
        
        return PuzzleState(tuple(board))
    
    def action_cost(self, s, a, sprime):
        return 1
    
    def is_tree_space(self):
        return False

initial_state = PuzzleState((
    7,2,4,
    5,0,6,
    8,3,1
))

class ManhattanHeuristic(Heuristic):
    # h(n) = |x1 - x2| + |y1 - y2|
    def __call__(self, state: PuzzleState) -> float:
        distance = 0
        cols = state.board_cols

        for idx, tile in enumerate(state.board):
            if tile == 0:
                continue
            current_row, current_col = divmod(idx, cols)
            goal_row, goal_col = divmod(tile - 1, cols)
            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)
        return distance

problem = Puzzle(initial_state, heuristic=ManhattanHeuristic())
# problem = Puzzle(initial_state)
# solver = BreadthFirstSearchSolver()
solver = AStarSearchSolver(problem)
solution = solver.solve(problem)

print(solution)
