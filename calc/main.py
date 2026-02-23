import mymath

print("Addition:", mymath.add(10, 5))
print("Subtraction:", mymath.subtract(10, 5))
print("Multiplication:", mymath.multiply(10, 5))

try:
    print("Division:", mymath.divide(10, 0))
except ZeroDivisionError:
    print("Cannot divide by zero!")