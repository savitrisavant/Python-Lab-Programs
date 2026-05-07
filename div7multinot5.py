def divisible_numbers():
    a=1000
    b=2000
    print("Numbers which are divisible 7 but not multiple of 5 are:")
    for i in range(a,b+1):
        if i%7==0 and i%5!=0:
            print(i)
divisible_numbers()