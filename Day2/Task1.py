# Practice programs such as:

# 1. Check whether a number is even or odd. 
# 2. Find the largest of three numbers. 
# 3. Calculate factorial. 
# 4. Check whether a number is prime. 
# 5. Reverse a number. 
# 6. Print multiplication tables. 

# 1. Check whether a number is even or odd. 

def check_even_odd(num):
        if num % 2 == 0:
            return "Even"

        else:
           return "Odd"

num = 8

ans = check_even_odd(num)
print(f"{num} is {ans}")

print(end="\n")

# 2. Find the largest of three numbers. 

a = 34
b = 67
c = 89

if a > b and a > c:
    print(f"a is largest from them, a is {a}")
elif b > a and b > c:
    print(f"b is largest from them, b is {b}")
else:
    print(f"c is largest from them, c is {c}")

print(end="\n")

# 3. Calculate factorial. 

def cal_factorial(num):
    factorial = 1 

    for i in range(1, num+1):
        factorial = factorial * i

    return factorial

num = 10
ans = cal_factorial(num)

print(f"Factorial of {num} is {ans}")

print(end="\n")

# 4. Check whether a number is prime. 

def check_prime(num):

    for i in range(2, num):
        if num % i == 0:
            return "Is not prime"
        else:
            return "Is prime"

num = 7

ans = check_prime(num)
print(f"{num} {ans}")

print(end="\n")

# 5. Reverse a number. 

def reverse_number(number):
    reverse = 0

    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10
    return reverse

number = 76348
ans = reverse_number(number)

print(f"Reversed of {number} is {ans}")
print(end="\n")

# Print Multiplication Table in Python

def multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} * {i} = {num * i}")

num = 8

print(f"Multiplication of Table {num} : ")
multiplication_table(num)
