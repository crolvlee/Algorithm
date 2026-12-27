import sys
from collections import deque
# sys.stdin = open("input.txt", "r")

# 동, 서, 남, 북, 동북, 동남, 서남, 서북
direction = [[0, 1], [0, -1], [1, 0], [-1, 0], [1, -1], [1, 1], [-1, 1], [-1, -1]]

while True:
    # 1. 입력받기
    w, h = map(int, input().split())
    if w == 0 and h == 0:
        break
    
    grid = []
    for _ in range(h):
        line = list(map(int, input().split()))
        grid.append(line)
        
    # 2. BFS로 탐색하기
    visited = [[False] * w for _ in range(h)]
    result = 0
        
    for i in range(h):
        for j in range(w):
            if visited[i][j] == False and grid[i][j] == 1:
                q = deque()
                q.append([i, j])
                visited[i][j] = True
                
                while q:
                    now_row, now_col = q.popleft()
                    for d_row, d_col in direction:
                        next_row = now_row + d_row
                        next_col = now_col + d_col
                        if 0 <= next_row < h and 0 <= next_col < w and visited[next_row][next_col] == False and grid[next_row][next_col] == 1:
                            q.append([next_row, next_col])
                            visited[next_row][next_col] = True
                
                result += 1
                
    print(result)
                