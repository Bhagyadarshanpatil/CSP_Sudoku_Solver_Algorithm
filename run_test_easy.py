import sudoku_dlx as dlx
import sudoku_dlx_csp as dlx_csp
import sudoku_mrv as mrv
import sudoku_mrv_fc as mrv_fc
import sudoku_mrv_csp as mrv_csp
import sudoku_mrv_ac3 as mrv_ac3

import copy
easy=open("dataset/easy.txt",'r')
medium=open("dataset/medium.txt",'r')
hard=open("dataset/hard.txt",'r')
diabolical=open("dataset/diabolical.txt",'r')
# dataset=[easy,medium,hard,diabolical]
dataset=[easy]

metrics=list() #index 0: mrv, 1: mrv_fc, 2: mrv_csp, 3: mrv_ac3, 4: dlx_csp, 5: dlx
for board_class in dataset:
    ind=-1
    batch_size=1000
    for i in range(6):
        metrics.append([])
        for j in range(500):
            metrics[i].append([])
            
    board_class.seek(0)
    for line in board_class:
        line = line.strip()
        if not line:
            continue
        else:
            ind+=1
            i=int(ind//batch_size)
            puzzle_id, board_str, difficulty = line.split()
            nums = [int(c) for c in board_str]
            board = [nums[i:i+9] for i in range(0, 81, 9)]

            if board_class == easy:
                board2=copy.deepcopy(board)
                solved_board,time,backtracks,max_depth = mrv.solve(board2);
                if metrics[0][i]:
                    metrics[0][i][0] = round((round(time,4)*3 + (metrics[0][i][0]))/2,4)
                    metrics[0][i][1] = int((backtracks + metrics[0][i][1])/2)
                    metrics[0][i][2] = int((max_depth + metrics[0][i][2])/2)
                else:
                    metrics[0][i].append(round(time,4)*3)
                    metrics[0][i].append(backtracks)
                    metrics[0][i].append(max_depth)
            
            board2=copy.deepcopy(board)
            solved_board,time,backtracks,max_depth = mrv_fc.solve(board2);
            
            if metrics[1][i]:
                metrics[1][i][0] = round((round(time,4)*3 + metrics[1][i][0])/2,4)
                metrics[1][i][1] = int((backtracks + metrics[1][i][1])/2)
                metrics[1][i][2] = int((max_depth + metrics[1][i][2])/2)
            else:
                metrics[1][i].append(round(time,4)*3)
                metrics[1][i].append(backtracks)
                metrics[1][i].append(max_depth)
            board2=copy.deepcopy(board)
            solved_board,time,backtracks,max_depth = mrv_csp.solve(board2);
            if metrics[2][i]:
                metrics[2][i][0] = round((round(time,4)*3 + metrics[2][i][0])/2,4)
                metrics[2][i][1] = int((backtracks + metrics[2][i][1])/2)
                metrics[2][i][2] = int((max_depth + metrics[2][i][2])/2)
            else:
                metrics[2][i].append(round(time,4)*3)
                metrics[2][i].append(backtracks)
                metrics[2][i].append(max_depth)
            
            board2=copy.deepcopy(board)
            solved_board,time,backtracks,max_depth = mrv_ac3.solve(board2);
            if metrics[3][i]:
                metrics[3][i][0] = round((round(time,4)*3 + metrics[3][i][0])/2,4)
                metrics[3][i][1] = int((backtracks + metrics[3][i][1])/2)
                metrics[3][i][2] = int((max_depth + metrics[3][i][2])/2)
            else:
                metrics[3][i].append(round(time,4)*3)
                metrics[3][i].append(backtracks)
                metrics[3][i].append(max_depth)
            
            board2=copy.deepcopy(board)
            solved_board,time,backtracks,max_depth = dlx_csp.solve(board2);
            if metrics[4][i]:
                metrics[4][i][0][0] = round((round(time[0],4)*3 + metrics[4][i][0][0])/2,4)
                metrics[4][i][0][1] = round((round(time[1],4)*3 + metrics[4][i][0][1])/2,4)
                metrics[4][i][1] = int((backtracks + metrics[4][i][1])/2)
                metrics[4][i][2] = int((max_depth + metrics[4][i][2])/2)
            else:
                metrics[4][i].append([])
                metrics[4][i][0].append(round(time[0],4)*3)
                metrics[4][i][0].append(round(time[1],4)*3)
                metrics[4][i].append(backtracks)
                metrics[4][i].append(max_depth)
            
            board2=copy.deepcopy(board)
            solved_board,time,backtracks,max_depth = dlx.solve(board2);
            if metrics[5][i]:
                metrics[5][i][0][0] = round((round(time[0],4)*3 + metrics[5][i][0][0])/2,4)
                metrics[5][i][0][1] = round((round(time[1],4)*3 + metrics[5][i][0][1])/2,4)
                metrics[5][i][1] = int((backtracks + metrics[5][i][1])/2)
                metrics[5][i][2] = int((max_depth + metrics[5][i][2])/2)
            else:
                metrics[5][i].append([])
                metrics[5][i][0].append(round(time[0],4)*3)
                metrics[5][i][0].append(round(time[1],4)*3)
                metrics[5][i].append(backtracks)
                metrics[5][i].append(max_depth)
    for i in range(6):
        print("metrics for i")
        print(metrics[i])    
