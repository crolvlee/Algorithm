n = int(input())
arr = [0, 0, 0]
dp = [0] * (n+3)

for _ in range(n):
    num = int(input())
    arr.append(num)

for i in range(3, n+3):
    dp[i] = max(dp[i-1], dp[i-2] + arr[i], dp[i-3] + arr[i-1] + arr[i])

print(dp[-1])