import sudoku, sudoku_solver,copy,time

class Node:
  def __init__(self):
    self.up=self
    self.down=self
    self.right=self
    self.left=self
    self.column= None

class Column(Node):
  def __init__(self,name):
    super().__init__()
    self.name=name
    self.size=0

class One(Node):
  def __init__(self, col, i, j, value):
    super().__init__()
    self.column=col
    self.i=i
    self.j=j
    self.val=value
    self.down = col
    self.up = col.up
    col.up.down = self
    col.up = self
    self.down.up = self
    col.size += 1

def create_columns(order=9):
  root=Column("root")
  columns=dict()

  def add_col(name):

    col = Column(name)
    columns[name] = col
    col.left = root.left
    col.right = root
    root.left.right = col
    root.left = col
    return col

  #create columns for cell constraints
  for i in range(order):
    for j in range(order):
      #to exclude prev satisfied constraints through pruning->
      if valid_set[i][j]:
        add_col(f"(cell({i},{j}))")

  #create columns for col constraints
  for i in range(order):
    for j in range(1,10):
      add_col(f"C{i}#{j}")

  #create columns for row constraints
  for i in range(order):
    for j in range(1,10):
      add_col(f"R{i}#{j}")

  #create columns for block constraints
  for i in range(order):
    for j in range(1,10):
      add_col(f"B{i}#{j}")

  return root, columns

def box_number(i,j):
  box_size=3
  return (i//box_size)*box_size + j//box_size

def insert_row(columns, i, j, valid_nums):
  for n in valid_nums:
    col_names = [
          f"(cell({i},{j}))",
          f"R{i}#{n}",
          f"C{j}#{n}",
          f"B{box_number(i,j)}#{n}"
      ]
    nodes = []
    for name in col_names:
      node = One(columns[name],i,j,n)#sending i,j and value "n" just to retrive the position and value of the cell that satisfied the constraint.
      nodes.append(node)
      # horizontal linking

    for k in range(4):
      nodes[k].right = nodes[(k+1) % 4]
      nodes[k].left  = nodes[(k-1) % 4]



def create_rows(column, valid_set):
  for i in range(order):
    for j in range(order):
      if valid_set[i][j]:
        insert_row(column,i,j,valid_set[i][j])

def mrv_col(root):
  mrv_col=root.right
  temp=root.right
  while(temp!=root):
    if temp.size == 0:
      return temp
    if mrv_col.size>temp.size:
      mrv_col=temp
    temp=temp.right
  return mrv_col

def unlink_rows(row):
  temp=row.right
  while(temp != row):
    temp.up.down=temp.down
    temp.down.up=temp.up
    temp.column.size -= 1
    temp=temp.right
  return

def link_rows(row):
  temp=row.left
  while(temp != row):
    temp.down.up=temp
    temp.up.down=temp
    temp.column.size += 1
    temp=temp.left
  return

def cover(col):
  col.right.left=col.left
  col.left.right=col.right
  temp=col.down
  while(temp!=col):
    unlink_rows(temp)
    temp=temp.down
  return

def uncover(col):
  temp=col.up
  while(temp!=col):
    link_rows(temp)
    temp=temp.up
  col.right.left=col
  col.left.right=col
  return

def search(solution, root,depth):
  global no_of_backtracks
  global sol
  global max_depth
  if depth>max_depth:
    max_depth=depth
  if root.right==root:
    return True

  col=mrv_col(root)
  cover(col)
  row=col.down
  while(row!=col):
    solution.append([row,col])
    temp=row.right
    while(temp!=row):
      cover(temp.column)
      temp=temp.right
    if search(solution, root, depth+1):
      return True
    temp=row.left
    solution.pop()
    while(temp!=row):
      uncover(temp.column)
      temp=temp.left
    row=row.down
  uncover(col)
  no_of_backtracks+=1
  return False

valid_set=list()
order=int()
no_of_backtracks=0
max_depth=0
def solve(board1):
  global valid_set; global order; global no_of_backtracks; global max_depth
  no_of_backtracks=0
  max_depth=0
  board=copy.deepcopy(board1)
  board, valid_set, dicard=sudoku_solver.solve(board,None,dict()) #csp part
  order=len(board)
  start = time.perf_counter()
  valid_set=sudoku.create_set(board,order)
  # DLX setup
  no_rows=0
  root, columns = create_columns(9)
  #columns -> dict with key = col name, and value = pointer to that col

  create_rows(columns, valid_set)
  for col in columns:
    if (columns[col].size == 0):
      cover(columns[col])
  solution=list()
  # DLX algo
  m = time.perf_counter()
  search(solution,root,0)
  for node in solution:
    board[node[0].i][node[0].j]=node[0].val
    valid_set[node[0].i][node[0].j]=set()
  end = time.perf_counter()
  # m-start = time for dlx set up
  # end - m = time for search
  return board, [m-start, end-m] , no_of_backtracks, max_depth