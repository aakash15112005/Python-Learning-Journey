'''
s1={10, 20, 30, 40, 50}
print("original set ",s1)
s1.add(60)
print("after add ",s1)
s1.update([70,80,90])
print("after update ",s1)
s1.remove(30)
print("after remove " ,s1)
s1.discard(100)
print("after discard ",s1)

'''
#Set Mathematical Operations
'''
a={10,20,30,40,50}
b={30,40,50,60,70}
print(a|b)
print(a&b)
print(a-b)
print(b-a)
print(a^b)
'''
#Set Relationships
'''
a = {10, 20, 30}
b = {10, 20, 30, 40, 50}
c = {60, 70, 80}

print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))
print(a.isdisjoint(b))
print(c.issubset(a))
'''

#Set Practice
'''
numbers=[]

for i in range(10):
    num=int(input("enter a number :"))
    numbers.append(num)
print("original list ",numbers)

unique=set(numbers)
print("set without duplicate ",unique)

duplicate=len(numbers)-len(unique)
print("duplicates removed ",duplicate)
'''
#Set Practice

class_a = {"Rahul", "Amit", "Jay", "Karan", "Smit"}
class_b = {"Jay", "Smit", "Raj", "Amit", "Vijay"}

print("students in both classes ",class_a & class_b)
print("students only in Class A ",class_a - class_b)
print("students only in Class B ",class_b - class_a)
print("all unique students ",class_a | class_b)
comman=class_a & class_b
print("common to both classes ",len(comman))
