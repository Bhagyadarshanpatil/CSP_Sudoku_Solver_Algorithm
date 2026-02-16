import sudoku, math, copy, time

order=int()
board = list()
valid_set=list()
rec_stack=list()
no_of_backtracks=0
max_depth=0

def check_board_validity(num,row,col):
  row_start=row//math.sqrt(order) * math.sqrt(order)
  col_start=col//math.sqrt(order) * math.sqrt(order)
  for i in range(order):
    r=int (i//math.sqrt(order) + row_start)
    c=int (i%math.sqrt(order) + col_start)
    if board[r][c] == num:
      # print("failed box constraint at (",r,",",c,")")
      return False
    elif board[i][col] == num :
      # print("failed col constraint at (",i,",",col,")")
      return False
    elif board[row][i] == num:
      # print("failed col constraint at (",row,",",i,")")
      return False
  return True

def backtrack_my_version(valid_set, depth):
  global no_of_backtracks, rec_stack
  global max_depth
  if depth>max_depth:
    max_depth=depth
  
  min=[[1,2,3,4,5,6,7,8,9,10],0,0]
  #mrv hueristic
  for i in range(order):
    for j in range(order):
      if len(valid_set[i][j]) < len(min[0]) and len(valid_set[i][j])!=0:
        min[0] = list(valid_set[i][j])
        min[1] = i
        min[2] = j
  if (min[0] == [1,2,3,4,5,6,7,8,9,10]):
    return True
  
  sol = False
  for i, num in enumerate(min[0]):
    if (check_board_validity(num, min[1], min[2])):
      board[min[1]][min[2]] = num
      valid_set[min[1]][min[2]].clear()
      sol = backtrack_my_version(valid_set, depth+1)
      if not sol:
        # cond failed, restore prev state
        board[min[1]][min[2]]=0
        valid_set[min[1]][min[2]]=set(min[0])
      else:
        return True
  if sol:
    return True
  else:
    no_of_backtracks+=1
    return False

def solve(board1):
  global valid_set; global order; global board; global max_depth
  global no_of_backtracks
  no_of_backtracks=0
  max_depth=0
  board=copy.deepcopy(board1)
  order=len(board)
  start = time.perf_counter()
  valid_set=sudoku.create_set(board,order)
  backtrack_my_version(valid_set,0)
  end = time.perf_counter()
  return board, end-start, no_of_backtracks, max_depth
  