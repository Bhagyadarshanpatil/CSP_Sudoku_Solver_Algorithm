whole={1,2,3,4,5,6,7,8,9}
order=9
box_size = int(order**0.5)

###############################################################################
class boards:
  exp=[
      [0, 0, 8, 0, 0, 7, 9, 0, 0],
      [0, 4, 2, 0, 0, 5, 0, 0, 0],
      [0, 0, 0, 6, 0, 0, 0, 5, 0],
      [0, 0, 3, 0, 0, 6, 8, 0, 1],
      [0, 0, 0, 0, 0, 0, 0, 0, 6],
      [9, 0, 0, 0, 7, 0, 0, 0, 0],
      [0, 8, 0, 1, 3, 0, 4, 7, 0],
      [0, 0, 0, 0, 9, 0, 0, 0, 0],
      [0, 1, 0, 0, 0, 0, 0, 0, 0]
  ]

  easy_1=[
      [9, 0, 6, 0, 1, 3, 0, 0, 8],
      [0, 5, 8, 0, 0, 0, 0, 9, 0],
      [0, 3, 0, 0, 0, 0, 0, 1, 0],
      [0, 6, 0, 8, 0, 0, 9, 2, 0],
      [0, 0, 3, 4, 0, 9, 1, 0, 0],
      [0, 4, 9, 0, 0, 6, 0, 3, 0],
      [0, 9, 0, 0, 0, 0, 0, 8, 0],
      [0, 1, 0, 0, 0, 0, 6, 7, 0],
      [4, 0, 0, 9, 6, 0, 3, 0, 1]
  ]

  medium_1=[
      [5, 1, 6, 0, 0, 3, 4, 2, 0],
      [7, 0, 0, 2, 0, 4, 0, 8, 0],
      [0, 2, 8, 5, 7, 0, 0, 0, 1],
      [1, 0, 0, 3, 6, 0, 0, 4, 0],
      [2, 3, 0, 0, 0, 0, 0, 7, 6],
      [0, 0, 0, 0, 9, 1, 3, 0, 0],
      [0, 4, 0, 0, 0, 7, 5, 6, 0],
      [3, 0, 1, 0, 0, 0, 2, 0, 0],
      [0, 8, 0, 0, 0, 9, 0, 0, 3]
  ]

  hard_1=[
      [0, 0, 0, 0, 0, 0, 8, 6, 0],
      [0, 0, 0, 8, 0, 7, 0, 0, 0],
      [8, 0, 0, 0, 3, 6, 1, 0, 2],
      [7, 0, 0, 0, 0, 0, 0, 9, 3],
      [0, 0, 5, 0, 0, 0, 4, 0, 0],
      [1, 8, 0, 0, 0, 0, 0, 0, 6],
      [6, 0, 8, 1, 9, 0, 0, 0, 7],
      [0, 0, 0, 2, 0, 3, 0, 0, 0],
      [0, 3, 4, 0, 0, 0, 0, 0, 0]
  ]

  hard_2 = [
      [8, 7, 0, 6, 0, 4, 5, 0, 0],
      [1, 0, 0, 8, 0, 0, 0, 0, 0],
      [0, 0, 9, 0, 0, 0, 0, 0, 0],
      [0, 0, 0, 0, 0, 0, 0, 0, 4],
      [0, 0, 0, 0, 0, 8, 0, 0, 0],
      [0, 4, 0, 9, 0, 7, 0, 2, 5],
      [0, 0, 0, 0, 7, 0, 4, 9, 2],
      [6, 0, 0, 0, 9, 0, 0, 0, 1],
      [0, 2, 0, 0, 0, 1, 7, 0, 6]
  ]

  extreme_1=[
    [0, 0, 8, 0, 0, 7, 9, 0, 0],
    [0, 4, 2, 0, 0, 5, 0, 0, 0],
    [0, 0, 0, 6, 0, 0, 0, 5, 0],
    [0, 0, 3, 0, 0, 6, 8, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 6],
    [9, 0, 0, 0, 7, 0, 0, 0, 0],
    [0, 8, 0, 1, 3, 0, 4, 7, 0],
    [0, 0, 0, 0, 9, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0]
  ]

  extreme_2 = [
      [9, 0, 6, 0, 0, 8, 0, 5, 1],
      [0, 0, 0, 0, 0, 0, 0, 0, 3],
      [8, 0, 0, 2, 0, 0, 0, 0, 0],
      [0, 0, 0, 0, 0, 5, 3, 0, 0],
      [0, 0, 9, 0, 0, 0, 2, 0, 0],
      [0, 1, 0, 4, 0, 0, 0, 9, 5],
      [0, 4, 0, 0, 7, 0, 0, 0, 0],
      [0, 0, 0, 0, 0, 0, 9, 0, 0],
      [0, 0, 1, 0, 0, 2, 0, 6, 8]
  ]

  extreme_3= [
      [0, 0, 0, 1, 0, 2, 0, 0, 0],
      [0, 6, 0, 0, 0, 0, 0, 7, 0],
      [0, 0, 8, 0, 0, 0, 9, 0, 0],
      [4, 0, 0, 0, 0, 0, 0, 0, 3],
      [0, 5, 0, 0, 0, 7, 0, 0, 0],
      [2, 0, 0, 0, 8, 0, 0, 0, 1],
      [0, 0, 9, 0, 0, 0, 8, 0, 5],
      [0, 7, 0, 0, 0, 0, 0, 6, 0],
      [0, 0, 0, 3, 0, 4, 0, 0, 0]
  ]

  wh = [
      [8, 0, 0, 0, 0, 0, 0, 0, 0],
      [0, 0, 3, 6, 0, 0, 0, 0, 0],
      [0, 7, 0, 0, 9, 0, 2, 0, 0],
      [0, 5, 0, 0, 0, 7, 0, 0, 0],
      [0, 0, 0, 0, 4, 5, 7, 0, 0],
      [0, 0, 0, 1, 0, 0, 0, 3, 0],
      [0, 0, 1, 0, 0, 0, 0, 6, 8],
      [0, 0, 8, 5, 0, 0, 0, 1, 0],
      [0, 9, 0, 0, 0, 0, 4, 0, 0]
  ]

###############################################################################
class prints:
  # printing functions
  def print_board(board):
      order = len(board)
      box_size = int(order**0.5)
      separator = "+".join(["-" * (box_size * 2 + 1)] * box_size)

      for i, row in enumerate(board):
          if i > 0 and i % box_size == 0:
              print(separator)
          row_str = []
          for j, cell in enumerate(row):
              if j > 0 and j % box_size == 0:
                  row_str.append("| ")
              display_char = str(cell) if cell != 0 else '.'
              row_str.append(f"{display_char} ")
          print("".join(row_str))

  def print_set(grid):
      order = len(grid)
      cell_width = max(len(str(cell)) for row in grid for cell in row)
      for i, row in enumerate(grid):
          if i % box_size == 0 and i != 0:
              line_length = order * (cell_width + 1) + (box_size - 1) * 3 - 1
              print("-" * line_length)
          for j, cell_set in enumerate(row):
              if j % box_size == 0 and j != 0:
                  print(" | ", end="")
              cell_str = str(cell_set)
              print(f"{cell_str:<{cell_width}}", end=" ")
          print()

###############################################################################
def create_set_cell(arr, i, j, order, box_size):
  forbidden_numbers = {0}
  if arr[i][j] != 0:
    return set()
  for k in range(order):
    forbidden_numbers.add(arr[i][k])
    forbidden_numbers.add(arr[k][j])
  start_row = (i // box_size) * box_size
  start_col = (j // box_size) * box_size
  for i1 in range(start_row, start_row + box_size):
    for j1 in range(start_col, start_col + box_size):
      forbidden_numbers.add(arr[i1][j1])
  possible_numbers = whole - forbidden_numbers
  return possible_numbers

def create_set(board,order):
  box_size = int(order**0.5)
  arr=list()
  for i in range(order):
    arr.append(list())
    for j in range(order):
      arr[i].append(create_set_cell(board,i,j,order,box_size))
  return arr