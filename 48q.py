def divide_numbers(a, b):
    try:
        print("Result =", a / b)
    except ZeroDivisionError:
        print("Cannot Divide by Zero")
    except TypeError:
        print("Invalid Data Type")
    finally:
        print("Operation Complete")


try:
    a = eval(input("Enter First Number: "))
    b = eval(input("Enter Second Number: "))
    divide_numbers(a, b)
except:
    print("Invalid Input")