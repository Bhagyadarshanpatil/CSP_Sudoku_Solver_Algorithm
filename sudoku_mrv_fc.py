import sudoku
import numpy as np
import copy
import math, time


order=int()
board = list()
valid_set=list()
no_of_backtracks=0
box = int()
max_depth=0

def check_board_validity(board, num, row, col):
    rs = (row // box) * box
    cs = (col // box) * box

    for i in range(order):
        if board[row][i] == num:
            return False
        if board[i][col] == num:
            return False

        r = rs + i // box
        c = cs + i % box
        if board[r][c] == num:
            return False

    return True

def fc_remove(valid_set, num, row, col):
    trail = set()
    rs = (row // box) * box
    cs = (col // box) * box

    for i in range(order):
        # row
        if i != col and num in valid_set[row][i]:
            valid_set[row][i].remove(num)
            trail.add((row, i))

        # column
        if i != row and num in valid_set[i][col]:
            valid_set[i][col].remove(num)
            trail.add((i, col))

        # box
        r = rs + i // box
        c = cs + i % box
        if (r, c) != (row, col) and num in valid_set[r][c]:
            valid_set[r][c].remove(num)
            trail.add((r, c))

    return trail

def fc_restore(valid_set, num, trail):
    for r, c in trail:
        valid_set[r][c].add(num)

def fc_valid(board, valid_set):
    for i in range(order):
        for j in range(order):
            if board[i][j] == 0 and len(valid_set[i][j]) == 0:
                return False
    return True

def backtrack(board, valid_set, depth=0):
    global no_of_backtracks
    global max_depth
    if depth>max_depth:
        max_depth=depth
    
    # MRV selection
    min_domain = None
    row = col = -1

    for i in range(order):
        for j in range(order):
            if board[i][j] == 0:
                if min_domain is None or len(valid_set[i][j]) < len(min_domain):
                    min_domain = list(valid_set[i][j])
                    row, col = i, j

    # solved
    if min_domain is None:
        return True

    for num in min_domain:
        if check_board_validity(board, num, row, col):
            board[row][col] = num
            saved_domain = valid_set[row][col]
            valid_set[row][col] = set()

            trail = fc_remove(valid_set, num, row, col)

            if fc_valid(board, valid_set):
                if backtrack(board, valid_set, depth + 1):
                    return True

            # undo
            fc_restore(valid_set, num, trail)
            valid_set[row][col] = saved_domain
            board[row][col] = 0
    no_of_backtracks += 1
    return False

def solve(board1):
  global valid_set; global order; global no_of_backtracks; global board; global max_depth
  global box
  no_of_backtracks=0
  max_depth=0
  board=copy.deepcopy(board1)
  order=len(board)
  box = int(math.sqrt(order))
  start = time.perf_counter()
  valid_set=sudoku.create_set(board,order)
  backtrack(board,valid_set,0)
  end = time.perf_counter()
  return board, end-start, no_of_backtracks, max_depth