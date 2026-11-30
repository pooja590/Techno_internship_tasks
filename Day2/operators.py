# Write programs using variables, operators, conditions, and loops.
 
# Arithematics Operator

a = 22
b = 2

print(f"Addition is : {a + b}")  

print(f"Subtraction is : {a - b}") 

print(f"Multiplication is : {a * b}")  

print(f"Division is : {a / b}") 

print(f"Floor Division is : {a // b}")  

print(f"Modulus is : {a % b}") 

print(f"Exponentiation is : {a ** b}")

print(end="\n")

# Compariosion Operator
print(f"------------------Comparision Operator----------------------")
a = 13
b = 33

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)
print(end = "\n")

# logical operators
print(f"------------------Logical Operator----------------------")

a = True
b = False
print(a and b)
print(a or b)
print(not a)
print(end = "\n")

print(f"------------------Assignemet Operator----------------------")
a = 10
b = a
print(b)
b += a
print(b)
b -= a
print(b)
b *= a
print(b)
b <<= a
print(b)
print(end = "\n")


print(f"------------------Identity Operator----------------------")
a = 10
b = 20
c = a

print(a is not b)
print(a is c)
print(end = "\n")

print(f"------------------Membership Operator----------------------")
x = 24
y = 20
my_list = [10, 20, 30, 40, 50]

if (x not in my_list):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in my_list):
    print("y is present in given list")
else:
    print("y is NOT present in given list")

print(end = "\n")

print(f"------------------Bitwise Operator----------------------")

a = 10
b = 4

print(a & b)
print(a | b)
print(~a)
print(a ^ b)
print(a >> 2)
print(a << 2)
print(end = "\n")

