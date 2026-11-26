import sys
from collections import deque
# sys.stdin = open('input.txt', 'r')
input = sys.stdin.readline

T = int(input())
for tc in range(T):
    # 1. 기존 단선들
    n = int(input())
    prevs = list(map(int, input().split()))
    edges = set()
    for i in range(n):
        for j in range(i+1, n):
            edges.add((prevs[i], prevs[j]))

    # 2. 단선들 바꾸기
    m = int(input())
    for _ in range(m):
        a, b = map(int, input().split())
        if (a, b) in edges:
            edges.remove((a, b))
            edges.add((b, a))
        elif (b, a) in edges:
            edges.remove((b, a))
            edges.add((a, b))

    # 3. 다음 노드 딕셔너리, indegrees 초기화
    next_nodes = {}
    for i in range(1, n+1):
        next_nodes[i] = []
    indegrees = [0 for _ in range(n+1)]

    for edge in edges:
        a = edge[0]
        b = edge[1]
        next_nodes[a].append(b)
        indegrees[b] += 1

    # 4. indegree가 0인 게 1개가 아닌 경우 경우 -> ?나 Impossible 출력
    cnt_first = indegrees[1:].count(0)
    if cnt_first == 0:
        print("IMPOSSIBLE")
        continue
    elif cnt_first > 1:
        print("?")
        continue

    # 5. 큐에 넣고 순회
    start_node = 0
    for i in range(1, n+1):
        if indegrees[i] == 0:
            start_node = i
    q = deque()
    q.append(start_node)
    result = []
    ambiguous = False

    while q:
        if len(q) > 1:
            ambiguous = True
            break
        now_node = q.popleft()
        result.append(now_node)

        for nxt in next_nodes[now_node]:
            indegrees[nxt] -= 1
            if indegrees[nxt] == 0:
                q.append(nxt)
                
    # 6. while 끝났는데 indegrees 0인거 남아 있으면 -> Impossible
    if ambiguous == True:
        print("?")
    elif len(result) < n:
        print("IMPOSSIBLE")
    else:
        print(" ".join(map(str, result)))
