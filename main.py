def caculate(j):
    if '+' in j:
        a, b = j.split('+')
        a = caculate(a)
        b = caculate(b)
        return (int(a) + int(b))
    elif '-' in j:
        a, b = j.split('-')
        a = caculate(a)
        b = caculate(b)
        return(int(a) - int(b))
    elif '*' in j:
        a, b = j.split('*')
        a = caculate(a)
        b = caculate(b)
        return(int(a) * int(b))
    elif '/' in j:
        a, b = j.split('/')
        a = caculate(a)
        b = caculate(b)
        if int(b) == 0 :
            return("0으로 나눌수 없음")
        else:
            return(int(a) / int(b))
    else :
        return j

a = input()

result = []
parent = []
stack = []

for i,j in enumerate(a):
    if j == '(':
        stack.append(i)
    elif j == ')':
        start = stack.pop()
        parent.append(a[start:i+1])

for i,j in enumerate(parent):
    j = j.replace('(', '').replace(')', '')
    result.append(caculate(j))


print(result)

    
