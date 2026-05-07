n=int(input("Enter a number:"))
if n<=0:
    print("Enter a positive number:")
else:
    print("The first n natural numbers:")
    for i in range (1,n+1):
        print(i)