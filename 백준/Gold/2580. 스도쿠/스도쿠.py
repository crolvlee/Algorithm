import sys
# sys.stdin = open("input.txt", "r")

board = []
for i in range(9):
    line = list(map(int, input().split()))
    board.append(line)
        
zero_dict = {}
zero_arr = []
for i in range(9):
    for j in range(9):
        if board[i][j] == 0:
            zero_dict[(i, j)] = []
            zero_arr.append((i, j))
            num_arr = [True] * 10
            
            # 1. 가로 찾기
            for k in range(9):
                num_arr[board[i][k]] = False
            
            # 2. 세로 찾기
            for k in range(9):
                num_arr[board[k][j]] = False
            
            # 3. 3x3 찾기
            for a in range(i//3 * 3, i//3 * 3 + 3):
                for b in range(j//3 * 3, j//3 * 3 + 3):
                    num_arr[board[a][b]] = False
                    
            for k in range(1, 10):
                if num_arr[k] == True:
                    zero_dict[(i, j)].append(k)


zero_cnt = len(zero_arr)
now_board = [row[:] for row in board]
            
# 백트래킹
def BT(depth):
    if depth == zero_cnt:
        return True
    
    now_pos = zero_arr[depth]
    now_row, now_col = now_pos[0], now_pos[1]
    
    for num in zero_dict[now_pos]:
        # 스도쿠 되는지 체크
        check = True
        
        # 1. 가로
        for i in range(9):
            if now_board[now_row][i] == num:
                check = False
                break
        
        # 2. 세로
        if check == True:
            for i in range(9):
                if now_board[i][now_col] == num:
                    check = False
                    break
        
        # 3. 3x3
        if check == True:
            for a in range(now_row//3 * 3, now_row//3 * 3 + 3):
                for b in range(now_col//3 * 3, now_col//3 * 3 + 3):
                    if now_board[a][b] == num:
                        check = False
                        break
                    
        if check == True:
            now_board[now_row][now_col] = num
            completed = BT(depth + 1)
            if completed == True:
                return True
            now_board[now_row][now_col] = 0
    
    return False
        
BT(0)

for i in range(9):
    print(*now_board[i])