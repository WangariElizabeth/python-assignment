#Variables
#Q1
name="Winnie"
print(name)
age=20
print(age)
is_student="true"
print(is_student)

#Q2
first_name="Grace"
last_name="Faith"
full_name="Grace Faith"
print("My name is",full_name)

#string Concatenation
#Q3
first_name="Grace"
last_name="Faith"
full_name=first_name + " " + last_name
print(full_name)

#Q4
name="Alice"
age=20
print(f"My name is {name} and I am {age} years old")

#user input
#Q5
name=input("enter your name : ")
print("hello! " + name)

#6
num1=int(input("enter the first number: "))
num2=int(input("enter the second number: "))
sum=num1 + num2

print(sum)

#arithmetic operators
#Q7
a=15
b=4
print(a+b)
print(a-b)
print(a*b)
print(a%b)
print(a**b)

#conditionals
#Q8
age= int(input("Enter your age : "))
if age >=18:
  print("you are an adult")

elif age >=13:
  print("you are a teenager")

else:
  print("you are a child")

#Q9
num= int(input("Enter a number : "))
if num % 2 ==0:
  print("even number")
else:
  print("odd number")

  #loops
  #Q10
for i in range(5):
  print (i)

#Q11
count=40
while count>=6:
  print(count)
  count -=1
  
  #Functions
  #Q12
def greet_user(name=input("enter your name:")):
 
 print("hello" ,name)
 
greet_user()