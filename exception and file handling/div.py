try:
    a = int(input("enter first number: "))
    b = int(input("enter second number: "))

    print(a/b)

except ZeroDivisionError:
    print("cannot divide by 0")

finally: 
    print("Execution is complete")