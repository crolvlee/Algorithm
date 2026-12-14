import sys
# sys.stdin = open("input.txt", "r")

N = int(input())
arr = list(map(int, input().split()))

stack = []
result = [-1] * N

for i in range(N):
    if len(stack) == 0:
        stack.append((arr[i], i))
        continue
    
    while len(stack) > 0 and stack[-1][0] < arr[i]:
        out = stack.pop()
        out_num = out[0]
        out_idx = out[1]
        
        result[out_idx] = arr[i]
    
    stack.append((arr[i], i))
        
print(*result)