import sys
from collections import deque
# sys.stdin = open("input.txt", "r")

V = int(input())
graph = {}

for _ in range(V):
    line = list(map(int, input().split()))
    now = line[0]
    graph[now] = []
    for i in range(1, len(line) - 1, 2):
        graph[now].append([line[i], line[i+1]])


def BFS(start_node, V):
    q = deque()
    q.append([start_node, 0])
    visited = [False] * (V+1)
    visited[start_node] = True
    max_node = start_node
    max_dist = 0

    while q:
        now_node, now_dist = q.popleft()

        if now_dist > max_dist:
            max_node = now_node
            max_dist = now_dist

        for neighbor in graph[now_node]:
            neighbor_node, neighbor_dist = neighbor[0], neighbor[1]
            if visited[neighbor_node] == False:
                visited[neighbor_node] = True
                q.append([neighbor_node, now_dist + neighbor_dist])

    return max_node, max_dist

# 1. 지름의 한 쪽 끝 구하기
end_node, _ = BFS(1, V)

# 2. 나머지 한 쪽 끝 구하기
_, diameter = BFS(end_node, V)

print(diameter)