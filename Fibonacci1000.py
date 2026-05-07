a,b=0,1
total=0
print("Fibonacci sequence not exceed 1000:")
while a<=1000:
    print(a)
    if a%2==0:
        total+=a
    a,b=b,a+b
print("Sum of even valued numbers:",total)