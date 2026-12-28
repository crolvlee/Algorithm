n, k = map(int, input().split())
arr = []
for _ in range(n):
    arr.append(int(input()))
    
dp = [0] * (k+1)
dp[0] = 1

for a in arr:
    for i in range(a, k+1):
        dp[i] += dp[i-a]
        
print(dp[-1])