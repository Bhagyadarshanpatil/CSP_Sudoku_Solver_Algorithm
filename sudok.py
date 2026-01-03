import numpy as np
import copy
import math

def print_2d_set(valid_set):
  for i in range(order):
    print()
    for j in range(order):
      print(valid_set[i][j],end=" ")

def create_set(arr, i, j, order, box_size):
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

def del_elem_row(valid_set,row,col,uniq):
  for i in range(order):
    if i==col:
      continue
    else:
      valid_set[row][i].difference_update(uniq)

def del_elem_col(valid_set,row,col,uniq):
  for i in range(order):
    if i==row:
      continue
    else:
      valid_set[i][col].difference_update(uniq)

def del_elem_block(valid_set,row,col,uniq):
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size

  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if i==row and j==col:
        continue
      else:
        valid_set[i][j].difference_update(uniq)

def clear_elem(uniq,valid_set,row,col):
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

def unary_elem(valid_set,row,col):
  uniq=valid_set[row][col]
  del_elem_block(valid_set,row,col,uniq)
  del_elem_col(valid_set,row,col,uniq)
  del_elem_row(valid_set,row,col,uniq)
  clear_elem(uniq,valid_set,row,col)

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


def intersect(valid_set):
  for i in range(order):
    for j in range(order):
      intersect_elem(valid_set,i,j)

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



def formatted_print(grid):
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

def del_naked_row(valid_set,row,col,uniq):
  for i in range(order):
    #print(row,",",i,end=" ")
    if valid_set[row][i].issubset(uniq):
      #print("continue")
      continue
    else:
      valid_set[row][i]=valid_set[row][i]-(uniq)

def del_naked_col(valid_set,row,col,uniq):
  for i in range(order):
    #print(i,",",col,end=" ")
    if valid_set[i][col].issubset(uniq):
      #print("continue")
      continue
    else:
      valid_set[i][col]=valid_set[i][col]-(uniq)

def del_naked_block(valid_set,row,col,uniq):
  start_row = (row // box_size) * box_size
  start_col = (col // box_size) * box_size

  for i in range(start_row, start_row + box_size):
    for j in range(start_col, start_col + box_size):
      if valid_set[i][j].issubset(uniq):
        continue
      else:
        valid_set[i][j]=valid_set[i][j]-(uniq)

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

def del_lb_col(elem,valid_set,col,blocked_row):
  #print("called del_lb_col, start_col=",blocked_row)
  for i in range(9):
    if valid_set[i][col] and i not in range(blocked_row,blocked_row+3):
      #print("i,col",i,col)
      #print("elem=",elem)
      valid_set[i][col].discard(elem)
  #print()

def del_lb_row(elem,valid_set,row,blocked_col):
  #print("called del_lb_row, start_row=",blocked_col)
  for j in range(9):
    if valid_set[row][j] and j not in range(blocked_col,blocked_col+3):
      #print("row,j",row,j)
      #print("elem=",elem)
      valid_set[row][j].discard(elem)
  #print()


def lock_and_block(valid_set,row,col):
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
  for key in lb.keys():
    if lb[key][1:10]=="lockedcol":
      del_lb_col(int(lb[key][0]),valid_set,int(lb[key][10]),start_row)
    elif lb[key][1:10]=="lockedrow":
      del_lb_row(int(lb[key][0]),valid_set,int(lb[key][10]),start_col)
  #print(lb)
  return

def check_shape(points):
  # now check if it forms a shape
  temp=[0]*len(points)
  shape_found=0
  i_val, j_val = -1,-1
  for i2 in range(int(math.sqrt(order))):
    for index,value in enumerate(points):
      if value[0]%int(math.sqrt(order))==i2:
        temp[index]=1

    for j2 in range(int(math.sqrt(order))):
      for index,value in enumerate(points):
        if value[1]%int(math.sqrt(order))==j2:
          temp[index]=1
      shape_found=is_all_ones(temp)
      if shape_found==1:
        j_val=j2
        i_val=i2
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


def is_all_ones(temp):
  for i in temp:
    if i==0:
      return 0
  return 1
def print_list(lis):
  for i in lis:
    print(i,end=" ")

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
      real_empty_rectangle(valid_set,num,box_number(row,col),i_val,j_val)



def real_empty_rectangle(valid_set,num,box_num,i_val,j_val):
  # now just check for conjugate pairs i_val row or j_val col, and make sure the conjugate pairs are not in the same box as the shape, nor are both of them in the same box
  # check for j_val
  for i in range(order):
    if box_number(i,j_val)==box_num:
      continue
    if num in valid_set[i][j_val]: # i.e num found, at row i, checking if it's conjugate pair exists
      conj_found, conj_i, conj_j = conjugate_pair(valid_set,num,"row",i,j_val)
      if conj_found:
        check_ER(valid_set,num,i_val,conj_j)
  # check for i_val
  for j in range(order):
    if box_number(i_val,j)==box_num:
      continue
    if num in valid_set[i_val][j]: # i.e num found, at col j, checking if it's conjugate pair exists
      conj_found, conj_i, conj_j = conjugate_pair(valid_set,num,"col",i_val,j)
      if conj_found:
        check_ER(valid_set,num,conj_i,j_val)

def check_ER(valid_set,num,i,j):
  if num in valid_set[i][j]:
    valid_set[i][j].discard(num)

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
    conj_i=-1 # to hold the position of the conjugate pair if and when found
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


easy_2x2=[[0,0,0,3],[0,4,0,0],[1,0,0,4],[0,0,3,0]]
#whole={1,2,3,4}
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

hard_2=[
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
idk = [
    [8, 7, 0, 6, 0, 4, 5, 0, 0],
    [1, 0, 0, 8, 0, 0, 0, 0, 0],
    [0, 0, 9, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 4],
    [0, 0, 0, 0, 0, 8, 0, 0, 0],
    [0, 4, 0, 9, 0, 7, 0, 2, 5],
    [0, 0, 0, 0, 7, 0, 4, 9,  2],
    [6, 0, 0, 0, 9, 0, 0, 0, 1],
    [0, 2, 0, 0, 0, 1, 7, 0, 6]
]


board = idk


whole={1,2,3,4,5,6,7,8,9}
order=9
box_size = int(order**0.5)

valid_set=[[set(create_set(board,i,j,order,box_size)) for j  in range(order)] for i in range(order)]
temp_set=set()
while temp_set!=valid_set:
  temp_set=copy.deepcopy(valid_set)
  intersect(valid_set) # 
  check_naked(valid_set) #
  intersect(valid_set)

#implements lock & block for each block
for i in range(int(math.sqrt(order))):
  for j in range(int(math.sqrt(order))):
    lock_and_block(valid_set,int(i*math.sqrt(order)),int(j*math.sqrt(order)))

#implements empty rectangle for each block
for i in range(int(math.sqrt(order))):
  for j in range(int(math.sqrt(order))):
    empty_rectangle_v2(valid_set,int(i*math.sqrt(order)),int(j*math.sqrt(order)))

temp_set=set()
while temp_set!=valid_set:
  temp_set=copy.deepcopy(valid_set)
  intersect(valid_set)
  check_naked(valid_set)
  intersect(valid_set)
print("valid_set")
formatted_print(valid_set)
print()
print_board(board)