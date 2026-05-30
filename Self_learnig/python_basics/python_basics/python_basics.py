# Variables
name = "Youssef"
age = 18
height = 170
student = True

print(name)
print(age)
print(height)
print(is_student)

# Data Types
text = "Hello" #string
number = 10#integar
price = 5.5 #float


print(text)
print(number)
print(price)


# Input / Output
userName = input("Enter your name: ")
print("Welcome", userName)

# Operators
a = 10
b = 3

print(a + b) #addition
print(a - b) #
print(a * b)
print(a / b)
print(a % b)


print(a == b) #equal
print(a != b) #not equal
print(a > b)  #a greater than b
print(a < b)  #a smaller than

x = True
y = False

print(x and y) #and
print(x or y)  #or
print(not x)   #not

#if Conditions
age_input = int(input("Enter age: "))

if age_input < 18:
    print("Child")
elif age_input == 18:
    print("Just Adult")
else:
    print("Adult")

# Loops
for i in range(5):
    print(i)

i = 0
while i < 5:
    print(i)
    i=i+1

# Functions
def greet(name):
    print("Hello", name)

greet("Youssef")

# Lists
numbers = [1, 2, 3, 4, 5]

numbers.append(6)
numbers.remove(3)

print(numbers)
print(numbers[0])


