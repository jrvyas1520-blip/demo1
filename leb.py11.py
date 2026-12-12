a = {1,2,3,4,5}
a.add(6)
a.remove(3)
print(a)

set_7 = {1,2,3,4}
set_8 = {0,1,2,3}
set_7.union(set_8)
set_7.intersection(set_8)
set_7.difference(set_8)
print(set_7)

student ={"name": "alice", "age": 21, "grade":"a"}
print(student)
student['city'] = "gujrat"
print(student)
student['age'] = 21
print(student)
student.pop("grade")
print(student)


key = ['id','name','email']
value =[1,'jeny','jrvyas@gmail.com']
student = dict(zip(key,value))
print(student)

num=int('123')
tup=tuple(['1,2,3'])
lst=list((1,2,3))
det=dict([('a',1),('b',2)])
print("num")
print("Number:", num)
print("Tuple:", tup)
print("List:", lst)
print("Dictionary:", det)

num = [1, 2, 3, 4, 5, 6]
del num[5]
print(num)

num=int(input("enter a number:"))

if num % 2 == 0:
    print(num,"is an even number")
else:
    print(num,"is an odd number")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is an even number")
else:
    print(num, "is an odd number")
    
age = int(input("Enter your age: "))

if age >= 0:
    if age <= 12:
        print("Category: Child")
    else:
        if age <= 19:
            print("Category: Teenager")
        else:
            if age <= 59:
                print("Category: Adult")
            else:
                print("Category: Senior")
else:
    print("Invalid age entered.")


num=2
while num <50:
  print(num)
  num+=2


for i in range(1, 21):
   if i % 4 == 0:
      continue
   print(i)



for i in range(5,51,5):
  print(i)

for i in range(10,0,-1):
  print(i)
a = int(input("10: "))
b = int(input("20: "))
c = int(input("30 :"))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)
    
num = float(input("10: "))

if num > 0:
    print(num, "is a positive number (not neutral).")
elif num < 0:
    print(num, "is a negative number (not neutral).")
else:
    print(num, "is a neutral number.")

    
a = float(input("2.5: "))
b = float(input("3.6: "))
c = float(input("5.5: "))

if a >= b:
    if a >= c:
        maximum = a
    else:
        maximum = c
else:
    if b >= c:
        maximum = b
    else:
        maximum = c

print("Maximum number is:", maximum)

a = float(input("4.6: "))
b = float(input("7.9: "))
c = float(input("2'4: "))

if a <= b:
    if a <= c:
        minimum = a
    else:
        minimum = c
else:
    if b <= c:
        minimum = b
    else:
        minimum = c
       
if i range(1,21):
  if i % 4 == 0:
    continue
    print(i)
a= 14
if a> 10:
  print("a is greater then 10")
  print("a is greater")

 age = int(input('what is your age :'))

if age>18:
  print("you can vote")
else:
  print("you cannot vote")

 gread= int(input("my gread is 60"))
if gread <10:
  print('faill')
elif gread >55 and  gread >50:
  print('pass')
elif gread >15 and gread >10:
  print('you are week in study') 
num = int(input('Enter the number: '))
if num % 2 == 0:
  print("the number is even")
else:
  print("this number is odd")
age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")

elif age <= 12:
    print("You are a child")

elif age <= 19:
    print("You are a teenager")

elif age <= 59:
    print("You are an adult")

else:
    print("You are a senior")
a = "phone"
b = 20

print(f"the price of {a} is {b}")

a = a.replace("phone", "apple")
b = 5

print(f"the price of {a} is {b}")

a=input("enter a string: ")
a[0:14:2]

intro=input("enter your name")
lower_case=intro.lower()
print(lower_case)
upper_case=intro.upper()
print(upper_case)

for i in range(1, 21):
  if i % 4 == 0:
    continue
  print(i)










