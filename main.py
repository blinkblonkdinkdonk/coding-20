def fun1(n):
    return n*(n+1)/2

print("\nFunction1 result=", fun1(4))

def fun2(n):
    sum=0
    for i in range(1,n+1):
        sum+=i
    return sum
print("\nFunction2 result=",fun2(4))

def fun3(n):
    sum=0
    for i in range(1,n+1):
        for j in range(1,i+1):
            sum+=1
    return sum
print("\nFunction3 result= ",fun3(4))
    