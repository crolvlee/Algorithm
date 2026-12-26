N = int(input())
zero = [0] * (N+1)
one = [0] * (N+1)

zero[1] = 0
one[1] = 1

for i in range(2, N+1):
    zero[i] = one[i-1] + zero[i-1]
    one[i] = zero[i-1]
    
answer = zero[-1] + one[-1]
print(answer)