N = int(input())
A = list(map(int, input().split()))
arr = []

arr.append([A[0], A[0]])

for i in range(1, N):
    hab_arr = [A[i]]
    for j in range(0, i):
        if arr[j][0] < A[i]:
            hab_arr.append(arr[j][1] + A[i])

    arr.append([A[i], max(hab_arr)])

result = 0
for a in arr:
    result = max(result, a[1])

print(result)
