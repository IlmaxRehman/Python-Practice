class NegativeValueError(Exception):
    pass

age = int(input("Enter age"))

if age < 0 :
    raise NegativeValueError("Age cannot be negative")
