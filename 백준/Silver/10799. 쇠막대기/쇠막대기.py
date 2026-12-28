a = input()
stack = []
answer = 0

for i in range(len(a)):
    if a[i] == '(':
        stack.append('(')
    else:
        if a[i-1] == '(': # 레이저인 경우
            stack.pop()
            answer += len(stack)
        elif a[i-1] == ')':
            stack.pop()
            answer += 1

print(answer)