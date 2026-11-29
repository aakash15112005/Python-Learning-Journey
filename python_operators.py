
# ==========================================
# Python Operators
# ==========================================

# 1. Arithmetic operators

num1 = 100
num2 = 50
a = 5
b = 3

print("Arithmetic Operators")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor division:", num1 // num2)
print("Exponentiation:", a ** b)
print("Modulus:", num1 % num2)


# 2. Comparison operators

x = 25
y = 15

print("\nComparison Operators")
print("Equal to:", x == y)
print("Not equal to:", x != y)
print("Greater than:", x > y)
print("Less than:", x < y)
print("Greater than or equal to:", x >= y)
print("Less than or equal to:", x <= y)


# 3. Assignment operators

balance = 1000

print("\nAssignment Operators")
balance += 500
print("After adding 500:", balance)

balance -= 200
print("After subtracting 200:", balance)


# 4. Logical operators

a = 10
b = 5

print("\nLogical Operators")
print("and:", a > 5 and b < 10)
print("or:", a > 15 or b < 10)
print("not:", not (a > 5))


# 5. Membership operators

languages = ["python", "Java", "C++", "JavaScript", "C#"]
language = input("\nEnter a programming language: ")

print("Is the language in the list?", language in languages)
print("Is the language not in the list?", language not in languages)


# 6. Identity operators

list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("\nIdentity Operators")
print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("list1 is not list3:", list1 is not list3)
print("list1 == list3:", list1 == list3)


# 7. Operator precedence

print("\nOperator Precedence")
result = 10 + 5 * 2
print("10 + 5 * 2 =", result)
