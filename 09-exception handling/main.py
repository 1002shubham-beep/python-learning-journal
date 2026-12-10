# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1.try 2.except 3.finally

#ZeroDivisionError = 1/0
#TypeError = 1/"hello"
#ValueError = int("pizza")

try:
    number = int(input("Enter a number: "))
    print(1/number)
except ZeroDivisionError:
    print("You cant divide by zero idiot")
except ValueError:
    print("Enter only numbers please")
# except Exception:
#     print("Something went wrong")
finally:
    print("Do some cleanup here")