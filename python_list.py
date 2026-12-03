
# ==========================================
# Python Lists: Basics, Methods and Loops
# ==========================================

# 1. Creating lists

list1 = ["python", "java", "c#", "c++", "javascript"]
print(list1)

num = [10, 20, 30, 40, 50]

print(num[0])
print(num[2])
print(num[4])


# 2. Updating list elements

fruit = ["apple", "banana", "mango", "guava"]

fruit[1] = "kiwi"
print(fruit)


# 3. List slicing

num = [5, 10, 15, 20, 25, 30]

print(num[:3])
print(num[2:4])
print(num[-3:])
print(num[::-1])


# 4. Adding elements to lists

fruit = ["apple", "banana", "mango"]

fruit.append("orange")
print(fruit)

num = [10, 20, 40, 50]

num.insert(2, 30)
print(num)

l1 = [1, 2, 3]
l2 = [4, 5, 6]

l1.extend(l2)
print(l1)


# 5. Removing elements from lists

num = [10, 20, 30, 40, 50]

num.remove(30)
print(num)

num = [5, 10, 15, 20, 25]

num.pop(2)
print(num)

num = [5, 10, 15, 20, 25]

num.clear()
print(num)


# 6. Other important list methods

num = [50, 20, 40, 10, 30]

num.sort()
print(num)

num.sort(reverse=True)
print(num)

n = [1, 2, 3, 4, 5]

n.reverse()
print(n)

num = [10, 20, 30, 40, 50]

print(num.index(30))

num = [5, 2, 5, 3, 5, 4, 5]

print(num.count(5))


# 7. Traversing lists using for loops

num = [10, 20, 30, 40, 50]

for i in num:
    print(i)

fruit = ["apple", "banana", "mango", "kiwi", "grapes"]

for i in fruit:
    print(i)


# 8. Traversing lists using indexes

num = [5, 10, 15, 20, 25]

for i in range(len(num)):
    print(num[i])


num1 = [100, 200, 300, 400]

for i in range(len(num1)):
    print("Index:", i, "Value:", num1[i])


# 9. Reverse traversal using for loop

num = [10, 20, 30, 40, 50]

for i in range(len(num) - 1, -1, -1):
    print(num[i])


names = ["Amit", "Rahul", "Jay", "Raj"]

for i in range(len(names)):
    print("Index:", i, "Value:", names[i])


numbers = [10, 20, 30, 40, 50, 60]

for i in range(len(numbers) - 1, -1, -1):
    print(numbers[i])


# 10. Traversing lists using while loop

numbers = [5, 10, 15, 20, 25]

i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1


# 11. Reverse traversal using while loop

numbers = [10, 20, 30, 40, 50]

i = len(numbers) - 1

while i >= 0:
    print(numbers[i])
    i -= 1


# 12. Filtering even numbers

numbers = [10, 15, 20, 25, 30, 35, 40]

i = 0

while i < len(numbers):
    if numbers[i] % 2 == 0:
        print(numbers[i])

    i += 1


# 13. Finding the sum of list elements

numbers = [10, 20, 30, 40, 50]

total = 0

for i in numbers:
    total = total + i

print("Total is:", total)


# 14. Finding the largest element

numbers = [15, 45, 10, 80, 25, 60]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest is:", largest)


# 15. Finding the smallest element

numbers = [25, 10, 45, 5, 30, 15]

smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("Smallest is:", smallest)
