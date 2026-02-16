import sudoku, sudoku_solver_ac3, copy, time

board=list()
order=int()
no_of_backtracks=0
max_depth=0

def check_failed_cells(valid_set2):
  for i in range(order):
    for j in range(order):
      if len(valid_set2[i][j])==0 and not board[i][j]:
        return False
  return True

def backtrack_my_version(valid_set2, depth):
  global no_of_backtracks; global board
  global max_depth
  if depth>max_depth:
    max_depth=depth
  if not check_failed_cells(valid_set2):
    no_of_backtracks+=1
    return False

  min=[[1,2,3,4,5,6,7,8,9,10],0,0]

  for i in range(order):
    for j in range(order):
      if len(valid_set2[i][j]) < len(min[0]) and len(valid_set2[i][j])!=0:
        min[0] = list(valid_set2[i][j])
        min[1] = i
        min[2] = j

  if (min[0] == [1,2,3,4,5,6,7,8,9,10]):
    return True
  # print(f"depth: {depth} corr-({min[1]},{min[2]})")
  local_stack=dict()
  sol_found = False
  for ind, i in enumerate(min[0]):
    # print()
    # print(f"cell({min[1]},{min[2]})-> {i}  min[0]:{min[0]}")
    # print()
    # sudoku.prints.print_set(valid_set)
    # print()
    # sudoku.prints.print_board(board)
    # print()
  
    if (sol_found):
      # print("depth: ",depth," return True")
      return True
    else:
      valid_set2[min[1]][min[2]]=set([i])
      board, valid_set2, local_stack = sudoku_solver_ac3.solve(board,valid_set2,local_stack)
      # print(local_stack)

    sol_found = backtrack_my_version(valid_set2, depth+1)
    if (sol_found):
      # print("depth: ",depth," return True")
      return True
    else:
      for num in local_stack.keys():
        for pos in local_stack[num]:
          valid_set2[pos[0]][pos[1]].add(num)
      local_stack=dict()

  # cond failed, restore valid_set to it's former glory, solStack I stand behind you for now and forever
  for num in local_stack.keys():
    for pos in local_stack[num]:
      valid_set2[pos[0]][pos[1]].add(num)
  local_stack=dict()
  no_of_backtracks+=1
  return False

def solve(board1):
  global valid_set; global order; global no_of_backtracks; global board; global max_depth
  no_of_backtracks=0
  max_depth=0
  board=copy.deepcopy(board1)
  order=len(board)
  start = time.perf_counter()
  board, valid_set, solStack = sudoku_solver_ac3.solve(board,None,dict())
  backtrack_my_version(valid_set,0)
  end = time.perf_counter()
  return board, end-start, no_of_backtracks, max_depth
