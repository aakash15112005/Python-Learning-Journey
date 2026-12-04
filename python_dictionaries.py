#Problem 1: Student Marks Analysis
'''
student={
    "Aakash":100,
    "Parth":95,
    "Khanjan":90,
    "Himanshu":85,
    "Abhay":80
    }
print(student)

ave=sum(student.values())/len(student)
print("Average marks:" ,ave)

highest=0
topper=""

for name,marks in student.items():
    if marks>highest:
        highest=marks
        topper=name

print("Highest marks:",topper,"-",highest)        

lowest=101
lower=""

for name,marks in student.items():
    if marks<lowest:
        lowest=marks
        lower=name
        
print("Lowest marks:",lower,"-",lowest)
passed=0

for name,marks in student.items():
    if marks>=40:
        passed+=1

print("Passed students:",passed)        

#Problem 2 – Character Frequency Counter

text = "programming"
frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch]+=1
    else:
        frequency[ch]=1

print(frequency)        

#Problem 3: Word Frequency Counter

sentence = "python is easy and python is powerful"
frequency = {}
sen=(sentence.split())
print(sen)
for words in sen:
    if words in frequency:
        frequency[words]+=1
    else:
        frequency[words]=1

print(frequency)        

#Problem 4 – Find Duplicate Product Prices

products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Tablet": 20000,
    "Watch": 5000,
    "Camera": 50000
}
price_count={}
print(products)

for price in products.values():
    if price in price_count:
        price_count[price]+=1
    else:
        price_count[price]=1
        
for price, count in price_count.items():
    if count > 1:
        print(price, ":", count, "products")
        
#Final Dictionary Challenge

employees = {
    "E1": {"name": "Rahul", "salary": 25000},
    "E2": {"name": "Amit", "salary": 35000},
    "E3": {"name": "Neha", "salary": 45000},
    "E4": {"name": "Priya", "salary": 30000}
}
print(employees)

for i in employees:
    employees[i]["salary"]*=1.10
print(employees)    

total=0

for i in employees:
    total+=employees[i]["salary"]
print("total salary is : ",total)

heigest=0

for i in employees:
    if heigest<employees[i]["salary"]:
        heigest=employees[i]["salary"]
    
print(heigest)

count=0
for i in employees:
    if employees[i]["salary"]>30000:
        count+=1
print(count)        
'''

#Student Result Management System
students = {
    "S1": {"name": "Rahul", "marks": 85},
    "S2": {"name": "Amit", "marks": 42},
    "S3": {"name": "Neha", "marks": 92},
    "S4": {"name": "Priya", "marks": 35},
    "S5": {"name": "Karan", "marks": 76},
    "S6": {"name": "Riya", "marks": 58}
}

result={}
for i in students:
    if students[i]["marks"]>40:
        result[students[i]["name"]]="Pass"
    else:
        result[students[i]["name"]]="Fail"
print(result)

highest=0
topper=""

for i in students:
    if students[i]["marks"]>highest:
        highest=students[i]["marks"]
        topper=students[i]["name"]
print("Highest marks is :",highest)
print("Topper is :",topper)

total=0
for i in students:
    total+=students[i]["marks"]
average=total/len(students)
print("Average marks is ",average)    

grades = {
    "A": 0,
    "B": 0,
    "C": 0,
    "F": 0
}

for i in students:
    mark=students[i]["marks"]

    if mark>=80:
        grades["A"]+=1
    elif mark>=60:
        grades["B"]+=1
    elif mark>=40:
        grades["C"]+=1
    else:
        grades["F"]+=1

print(grades)        

top_students={}

for i in students:
    if students[i]["marks"]>average:
        top_students[i]=students[i]
print(top_students)        
