try:
    num1=int(input("enter the first number:"))
    num2=int(input("enter the second number:"))
    result=num1/num2
    print("result=",result)
except ZeroDivisionError:
    print("division by 0 is an error")
except ValueError:
    print("please enter valid whole numbers")
else:
    print("no exception")
finally:
    print("no matter what it executes")