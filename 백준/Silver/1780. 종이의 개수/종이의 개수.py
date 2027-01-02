N = int(input())
grid = []
for _ in range(N):
    grid.append(list(map(int, input().split())))

cnt_minus1 = 0
cnt_0 = 0
cnt_1 = 0

def recursion(start_row, start_col, now_len):
    # 모두 같은 수인지 확인
    start_num = grid[start_row][start_col]
    same = True
    for i in range(start_row, start_row + now_len):
        if same == False:
            break
        for j in range(start_col, start_col + now_len):
            if grid[i][j] != start_num:
                same = False
                break

    global cnt_minus1
    global cnt_0
    global cnt_1

    if same == True:
        if start_num == -1:
            cnt_minus1 += 1
        elif start_num == 0:
            cnt_0 += 1
        else:
            cnt_1 += 1
    else:
        next_len = int(now_len / 3)
        for i in range(3):
            for j in range(3):
                next_start_row = int(start_row + i * next_len)
                next_start_col = int(start_col + j * next_len)
                recursion(next_start_row, next_start_col, next_len)


recursion(0, 0, N)

print(cnt_minus1)
print(cnt_0)
print(cnt_1)
