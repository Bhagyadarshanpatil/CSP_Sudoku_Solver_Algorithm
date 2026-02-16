# initialization and set up
import copy
import math
import sudoku

# lock & block function
def lock_and_block(valid_set,row,col):
  global changed; global solStack
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size
  lb=dict()
  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      for num in valid_set[i][j]:
        for i1 in range(start_row, start_row + box_size):
          for j1 in range(start_col, start_col + box_size):
            if i1==i and j1==j:
              continue
            else:
              if num in valid_set[i1][j1]:
                if i1==i:
                  if num not in lb.keys():
                    lb[num]=f"{num}lockedrow{i}"
                  if num in lb.keys() and lb[num]!="blocked" and lb[num]!=f"{num}lockedrow{i}":
                    lb[num]="blocked"
                elif j1==j:
                  if num not in lb.keys():
                    lb[num]=f"{num}lockedcol{j}"
                  if num in lb.keys() and lb[num]!="blocked" and lb[num]!=f"{num}lockedcol{j}":
                    lb[num]="blocked"
                else:
                  lb[num]="blocked"
  #solStack a dict to hold all the modifications made to the valid_set to backtrack and restore incase the recursion fails.
  for key in lb.keys():
    if lb[key][1:10]=="lockedcol":
      elem=int(lb[key][0])
      col=int(lb[key][10])
      for i in range(9):
        if valid_set[i][col] and i not in range(start_row,start_row+3):
          if not changed:
            changed = True
          solStack.setdefault(elem, []).append([i,col])
          valid_set[i][col].discard(elem)

    elif lb[key][1:10]=="lockedrow":
      elem=int(lb[key][0])
      row=int(lb[key][10])
      for j in range(9):
        if valid_set[row][j] and j not in range(start_col,start_col+3):
          if not changed:
            changed = True
          solStack.setdefault(elem, []).append([row,j])
          valid_set[row][j].discard(elem)

# empty rectangle function
def check_shape(points):
  # now check if it forms a shape
  shape_found, i_val, j_val = 0,-1,-1
  x_points, y_points= list(), list()
  for index,value in enumerate(points):
    x_points.append(value[0])
    y_points.append(value[1])
  x_points, y_points = set(x_points), set(y_points)
  if len(x_points)==1 or len(y_points)==1:
    return shape_found, i_val, j_val
  temp=[0]*len(points)

  for i2 in range(int(math.sqrt(order))):
    for index,value in enumerate(points):
      if value[0]%int(math.sqrt(order))==i2:
        temp[index]=1

    for j2 in range(int(math.sqrt(order))):
      for index,value in enumerate(points):
        if value[1]%int(math.sqrt(order))==j2:
          temp[index]=1

      if all(temp): # all( ) returns true if all the values in the list are truthy, i.e 1s or True
        j_val=j2
        i_val=i2
        # print(f"shape found {valid_set[points[0][0]][points[0][1]]} ({i_val},{j_val})")
        break
      else:
        for index,value in enumerate(points):
          if value[1]%int(math.sqrt(order))==j2:
            temp[index]=0
    if shape_found==1:
      break
    else:
      for index,value in enumerate(points):
        if value[0]%int(math.sqrt(order))==i2:
          temp[index]=0
  return shape_found, i_val, j_val

def empty_rectangle_v2(valid_set,row,col):
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size
  total_set=set()
  lb=dict()# key=numbers, value= list of coordinates of all the occurance of the key number

  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      total_set=total_set | valid_set[i][j] # creates a superset of all possible numbers in a block
  for num in total_set:
    points=list()
    for i in range(start_row, start_row + box_size):
      for j in range(start_col, start_col + box_size):
        if num in valid_set[i][j]:
          points.append([i,j]) # for each number, finds all it's coordinates in the block
    lb[num]=points
  for num in list(lb.keys()): # a dict's size can't be changed in a loop, if itterating directly over the dict, therefore a list of all the keys is made using list() to itterate over.
    shape,i_val,j_val = check_shape(lb[num])
    i_val+=row
    j_val+=col
    if shape==0:
      lb.pop(num) # where ever shape is not found, it's removed
    else:
     # print(f"real_empty_rectangle was called for num:{num} pos ({i_val},{j_val})")
      real_empty_rectangle(valid_set,num,box_number(row,col),i_val,j_val)


def real_empty_rectangle(valid_set,num,box_num,i_val,j_val):
  # now just check for conjugate pairs i_val row or j_val col, and make sure the conjugate pairs are not in the same box as the shape, nor are both of them in the same box
  # check for j_val
  global changed; global solStack

  for i in range(order):
    if box_number(i,j_val)==box_num:
      continue
    if num in valid_set[i][j_val]: # i.e num found, at row i, checking if it's conjugate pair exists
      conj_found, conj_i, conj_j = conjugate_pair(valid_set,num,"row",i,j_val)
      if conj_found:
        if not changed:
          changed = True
        solStack.setdefault(num, []).append([i,j_val])
        valid_set[i][j_val].discard(num)

  # check for i_val
  for j in range(order):
    if box_number(i_val,j)==box_num:
      continue
    if num in valid_set[i_val][j]: # i.e num found, at col j, checking if it's conjugate pair exists
      conj_found, conj_i, conj_j = conjugate_pair(valid_set,num,"col",i_val,j)
      if conj_found:
          if num in valid_set[i_val][j]:
            if not changed:
              changed = True
            solStack.setdefault(num, []).append([i_val,j])
            valid_set[i_val][j].discard(num)

def conjugate_pair(valid_set,num,strg,i1,j1):
  # returns wether conjugate pair found or not, and if yes, it returns the coordinates of the conjugate pair

  if strg=="row":
    b_num=-1
    count=0
    conj_j=-1 # to hold the position of the conjugate pair if and when found
    for j in range(order):
      if num in valid_set[i1][j]:
        count+=1
        if j!=j1:
          conj_j=j
        if box_number(i1,j)==b_num:
          return 0, -1, -1
        elif count>2:
          return 0, -1, -1
        else:
          b_num=box_number(i1,j)
    return 1, i1, conj_j
  elif strg=="col":
    b_num=-1
    count=0
    conj_i=-1
    for i in range(order):
      if num in valid_set[i][j1]:
        count+=1
        if i!=i1:
          conj_i=1
        if box_number(i,j1)==b_num:
          return 0, -1, -1
        elif count>2:
          return 0, -1, -1
        else:
          b_num=box_number(i,j1)
    return 1, conj_i, j1


def box_number(i,j):
  return (i//box_size)*box_size + j//box_size

# entire Intersect function
def intersect(valid_set):
  for i in range(order):
    for j in range(order):
      intersect_elem(valid_set,i,j)

def intersect_elem(valid_set,row,col):
  if row>=order or col>=order:
    return
  if len(valid_set[row][col])==1:
    unary_elem(valid_set,row,col)
    intersectR(valid_set,row)
    intersectC(valid_set,col)
    intersectB(valid_set,row,col)
  if intersect_row(valid_set,row,col):
    intersectC(valid_set,col)
    intersectB(valid_set,row,col)
  if intersect_col(valid_set,row,col):
    intersectR(valid_set,row)
    intersectB(valid_set,row,col)
  if intersect_block(valid_set,row,col):
    intersectR(valid_set,row)
    intersectC(valid_set,col)

def intersectR(valid_set,row):
  for i in range(order**2):
    intersect_elem(valid_set,row,i)
def intersectC(valid_set,col):
  for i in range(order**2):
    intersect_elem(valid_set,i,col)
def intersectB(valid_set,row,col):
  block_set=set()
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size
  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      intersect_elem(valid_set,i,j)

def unary_elem(valid_set,row,col):
  uniq=valid_set[row][col]
  del_elem_block(valid_set,row,col,uniq)
  del_elem_col(valid_set,row,col,uniq)
  del_elem_row(valid_set,row,col,uniq)
  clear_elem(uniq,valid_set,row,col)

def del_elem_row(valid_set,row,col,uniq):
  global changed; global solStack
  for i in range(order):
    if i==col:
      continue
    else:
      elem_to_remove = valid_set[row][i].intersection(uniq)
      if elem_to_remove != set():
        changed = True
      for elem in elem_to_remove:
        solStack.setdefault(elem,[]).append([row,i])
        valid_set[row][i].remove(elem)

def del_elem_col(valid_set,row,col,uniq):
  global changed; global solStack
  for i in range(order):
    if i==row:
      continue
    else:
      elem_to_remove = valid_set[i][col].intersection(uniq)
      if elem_to_remove != set():
        changed = True
      for elem in elem_to_remove:
        solStack.setdefault(elem,[]).append([i,col])
        valid_set[i][col].remove(elem)

def del_elem_block(valid_set,row,col,uniq):
  global changed; global solStack
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size
  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if i==row and j==col:
        continue
      else:
        elem_to_remove = valid_set[i][j].intersection(uniq)
        if elem_to_remove != set():
          changed = True
        for elem in elem_to_remove:
          solStack.setdefault(elem,[]).append([i,j])
          valid_set[i][j].remove(elem)

def clear_elem(uniq,valid_set,row,col):
  global changed; global solStack
  elem_to_remove = valid_set[row][col].intersection(uniq)
  if elem_to_remove != set():
    changed = True
  for elem in elem_to_remove:
    solStack.setdefault(elem,[]).append([row,col])
    # valid_set[row][col].remove(elem)

  board[row][col]=uniq.pop()
  valid_set[row][col].clear()

def intersect_row(valid_set,row,col):
  row_set=set()
  for i in range(order):
    if i==col:
      continue
    else:
      row_set=row_set | valid_set[row][i]
  uniq=valid_set[row][col]-row_set
  if len(uniq)==1:
    del_elem_block(valid_set,row,col,uniq)
    del_elem_col(valid_set,row,col,uniq)
    clear_elem(uniq,valid_set,row,col)
    return True
  else:
    return False

def intersect_block(valid_set,row,col):

  block_set=set()
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size

  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if i==row and j==col:
        continue
      else:
        block_set=block_set | valid_set[i][j]
  uniq=valid_set[row][col]-block_set
  if len(uniq)==1:
    del_elem_col(valid_set,row,col,uniq)
    del_elem_row(valid_set,row,col,uniq)
    clear_elem(uniq,valid_set,row,col)
    return True
  else:
    return False

def intersect_col(valid_set,row,col):

  col_set=set()
  for i in range(order):
    if i==row:
      continue
    else:
      col_set=col_set | valid_set[i][col]
  uniq=valid_set[row][col]-col_set
  if len(uniq)==1:
    del_elem_block(valid_set,row,col,uniq)
    del_elem_row(valid_set,row,col,uniq)
    clear_elem(uniq,valid_set,row,col)
    return True
  else:
    return False

# detecting naked pairs functions
def del_naked_row(valid_set,row,col,uniq):
  global changed; global solStack

  for j in range(order):
    if valid_set[row][j].issubset(uniq):
      continue
    else:
      elem_to_remove = valid_set[row][j].intersection(uniq)
      if elem_to_remove != set():
            changed = True
      for elem in elem_to_remove:
        solStack.setdefault(elem,[]).append([row,j])
        valid_set[row][j].remove(elem)

def del_naked_col(valid_set,row,col,uniq):
  global changed; global solStack
  for i in range(order):
    if valid_set[i][col].issubset(uniq):
      continue
    else:
      elem_to_remove = valid_set[i][col].intersection(uniq)
      if elem_to_remove != set():
            changed = True
      for elem in elem_to_remove:
        solStack.setdefault(elem,[]).append([i,col])
        valid_set[i][col].remove(elem)

def del_naked_block(valid_set,row,col,uniq):
  global changed; global solStack
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size

  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if valid_set[i][j].issubset(uniq):
        continue
      else:
        elem_to_remove = valid_set[i][j].intersection(uniq)
        if elem_to_remove != set():
              changed = True
        for elem in elem_to_remove:
          solStack.setdefault(elem,[]).append([i,j])
          valid_set[i][j].remove(elem)


def check_row(valid_set,row,col):
  naked_match=list()
  max_union=set()
  for j in range(order):
    if valid_set[row][j] and valid_set[row][j].issubset(valid_set[row][col]):
      if len(valid_set[row][j])>len(max_union):
        max_union=valid_set[row][j]
      naked_match.append([row,j])
  if len(naked_match)==len(valid_set[row][col]) and len(naked_match)>0:
    for m in naked_match:
      del_naked_row(valid_set,m[0],m[1],max_union)


def check_col(valid_set,row,col):
  naked_match=list()
  max_union=set()
  for i in range(order):
    if valid_set[i][col] and valid_set[i][col].issubset(valid_set[row][col]):
      if len(valid_set[i][col])>len(max_union):
        max_union=valid_set[i][col]
      naked_match.append([i,col])
  if len(naked_match)==len(valid_set[row][col]) and len(naked_match)>0:
    for m in naked_match:
      del_naked_col(valid_set,m[0],m[1],max_union)


def check_block(valid_set,row,col):
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size
  naked_match=list()
  max_union=set()
  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if valid_set[i][j] and valid_set[i][j].issubset(valid_set[row][col]):
        if len(valid_set[i][j])>len(max_union):
          max_union=valid_set[i][j]
        naked_match.append([i,j])
  if len(naked_match)==len(valid_set[row][col]) and len(naked_match)>0:
    for m in naked_match:
      del_naked_block(valid_set,m[0],m[1],max_union)



def check_naked(valid_set):
  for i in range(order):
    for j in range(order):
      check_row(valid_set,i,j)
      check_col(valid_set,i,j)
      check_block(valid_set,i,j)

def intersect_and_naked(valid_set):

  temp_set=set()
  global changed; global solStack
  progress = True
  while progress:
    progress = False
    changed = False
    intersect(valid_set)
    # check_naked(valid_set)
    # intersect(valid_set)
    if changed:
        progress = True

def solve_B(valid_set1):
  intersect_and_naked(valid_set1)
  # for i in range(int(math.sqrt(order))):
  #   for j in range(int(math.sqrt(order))):
  #     lock_and_block(valid_set1,int(i*math.sqrt(order)),int(j*math.sqrt(order)))
  # intersect_and_naked(valid_set1)
  # for i in range(int(math.sqrt(order))):
  #   for j in range(int(math.sqrt(order))):
  #     empty_rectangle_v2(valid_set1,int(i*math.sqrt(order)),int(j*math.sqrt(order)))
  # intersect_and_naked(valid_set1)

order=int()
box_size=int()
board=list()
solStack=dict()

def solve(board1, valid_set, solSt):
  global order; global box_size; global board; global solStack
  order=len(board1)
  board=board1
  box_size = int(order**0.5)
  solStack=solSt
  if not valid_set:
    valid_set=sudoku.create_set(board,order)
  changed = False
  solve_B(valid_set)
  
  while changed:
    solve_B(valid_set)
  return board1 , valid_set, solStack
