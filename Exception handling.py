try:
    num1=int(input("Enter num1:"))
    num2=int(input("Enter num2:"))
    result=num1/num2
except ValueError:
    print("Enter a integer value:")
except ZeroDivisionError:
    print("Error:Cannot divided by zero")
else:
    print("Result:",result)
finally:
    print("Program excuted")