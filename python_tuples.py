#Question -> 1 
'''
numbers = (12, 45, 22, 67, 10, 89, 34, 56, 21, 8)

#Prints all elements using a for loop
for i in numbers:
    print(i)

#sum of all elements
sum=0
for i in numbers:
    sum=sum+i
print("sum is : ",sum)

#Finds the largest numbers

largest=numbers[0]
for i in numbers:
    if i>largest:
        largest=i
print("largest number is",largest)

#Finds the smallest numbers

smallest=numbers[0]
for i in numbers:
    if i<smallest:
        smallest=i
print("smallest number is ",smallest)        

#Counts how many even numbers are present

even=0
for i in numbers:
    if i%2==0:
        even+=1
print("Total even numbers are s",even)
'''

#Question -> 2
    
'''
num = (10, 20, 30, 20, 40, 50, 20, 60, 70, 80)

num1 = int(input("Enter a number: "))

# Check whether element exists
if num1 in num:
    print("Element found")

    # Find first index
    index = -1
    for i in range(len(num)):
        if num[i] == num1:
            index = i
            break

    print("First index:", index)

    # Count occurrences
    count = 0
    for i in num:
        if i == num1:
            count += 1

    print("Occurrences:", count)

else:
    print("Element not found")
'''

#Question -> 3
'''

num = (10, 20, 30, 20, 40, 10, 50, 30, 60, 20)

#find unique element

unique=[]
for i in num:
    if i not in unique:
        unique.append(i)
        
print("unique elements are ",unique)

#find number duplicate element

duplicate=len(num)-len(unique)
print("There are ",duplicate,"duplicate elements")

#find most frequent element

max_count=0
most_frequent=None

for i in unique:
    count=num.count(i)

    if count>max_count:
        max_count=count
        most_frequent=i

print("Most frequent number:", most_frequent)
'''

#Question -> 4

#getting 10 values from user

number=()

for i in range(10):
    num=int(input("Enter a number "))
    number=number+(num,)
print("Original tuple is ",number)

#tuple containing only even numbers

even=()
odd=()

for i in range(len(number)):
               if number[i]%2==0:
                   even=even + (number[i],)
               else:
                   odd=odd + (number[i],)
                   
print("Even numbers are ",even)
print("Odd numbers are ",odd)
    
#some of odd and even numbers
sum_even = 0
sum_odd = 0

for i in range(len(number)):
    if number[i] % 2 == 0:
        sum_even += number[i]
    else:
         sum_odd += number[i]

print("Sum of even numbers:", sum_even)
print("Sum of odd numbers:", sum_odd)        
