N, S = map(int, input().split())
arr = list(map(int, input().split()))

answer = 0

def DFS(depth, hab):
    global answer
    if depth == N:
        if hab == S:
            answer += 1
        
        return
    
    DFS(depth + 1, hab + arr[depth])
    DFS(depth + 1, hab)

DFS(0, 0)

if S == 0:
    answer -= 1
    
print(answer)