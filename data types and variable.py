
# ==========================================
# Python Basics: Variables, Data Types and Input
# ==========================================

# 1. Variables and data types

name = "Aakash"
age = 22
percentage = 90.5

print("Name:", name)
print("Age:", age)
print("Percentage:", percentage)

print("\nData types:")
print("name:", type(name))
print("age:", type(age))
print("percentage:", type(percentage))


# 2. Taking input and adding two numbers

num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2
print("Addition:", result)


# 3. Converting a string into an integer

a = "250"
b = int(a)
c = b + 50

print("\nString to integer conversion:")
print("Result:", c)


# 4. Converting an integer into other data types

x = 15

a = float(x)
b = str(x)
c = bool(x)

print("\nType conversion:")
print("Original value:", x)
print("Original type:", type(x))
print("Float value:", a, "| Type:", type(a))
print("String value:", b, "| Type:", type(b))
print("Boolean value:", c, "| Type:", type(c))
