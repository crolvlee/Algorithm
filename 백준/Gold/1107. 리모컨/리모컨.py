import sys
# sys.stdin = open("input.txt", "r")

N = int(input())
M = int(input())
broken = [False] * 10

if M > 0:
    arr = list(map(int, input().split()))
    for i in range(0, 10):
        if i in arr:
            broken[i] = True

def can_press(num):
    num_str = str(num)
    for ch in num_str:
        if broken[int(ch)] == True:
            return 0
    return len(num_str)


answer = abs(N - 100)    
for now_num in range(0, 1000000):
    now_cnt = can_press(now_num)
    if now_cnt > 0:
        answer = min(answer, now_cnt + abs(N - now_num))

print(answer)