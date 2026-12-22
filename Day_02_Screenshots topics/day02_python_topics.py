
# Topic 1: Variables

name = "Sai"
age = 23
city = "Latur"

print("Name:", name)
print("Age:", age)
print("City:", city)


# Topic 2: Data Types

name = "Sai"
age = 23
percentage = 85.5
is_student = True

print("Name:", name)
print("Age:", age)
print("Percentage:", percentage)
print("Is Student:", is_student)

print("Name Data Type:", type(name))
print("Age Data Type:", type(age))
print("Percentage Data Type:", type(percentage))
print("Student Data Type:", type(is_student))

# Topic 3: Strings

message = "Python is easy to learn"

print("Message:", message)
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Length:", len(message))

# Topic 4: Integers

num1 = 100
num2 = 50

print("First Number:", num1)
print("Second Number:", num2)
print("Addition:", num1 + num2)
print("Data Type:", type(num1))

# Topic 5: Float

price = 99.50
percentage = 85.5

print("Price:", price)
print("Percentage:", percentage)
print("Addition:", price + percentage)
print("Data Type:", type(price))

# Topic 6: Boolean

is_student = True
is_working = False

print("Is Student:", is_student)
print("Is Working:", is_working)
print("Data Type:", type(is_student))

# Topic 7: Lists

fruits = ["Apple", "Banana", "Mango"]

print("Fruits:", fruits)
print("First Fruit:", fruits[0])
print("Number of Fruits:", len(fruits))

fruits.append("Orange")
print("Updated Fruits:", fruits)

# Topic 8: Tuples

colors = ("Red", "Green", "Blue")

print("Colors:", colors)
print("First Color:", colors[0])
print("Number of Colors:", len(colors))
print("Data Type:", type(colors))

# Topic 9: Sets

numbers = {10, 20, 30, 20, 10}

print("Numbers:", numbers)
print("Number of Unique Elements:", len(numbers))
print("Data Type:", type(numbers))

# Topic 10: Dictionaries

student = {
    "name": "Sai",
    "age": 23,
    "city": "Latur"
}

print("Student Details:", student)
print("Name:", student["name"])
print("Age:", student["age"])
print("City:", student["city"])

# Topic 11: Operators

a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Greater Than:", a > b)
print("Equal To:", a == b)

# Topic 12: Conditions

marks = 75

if marks >= 90:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: C")
    
    # Topic 13: Loops

print("For Loop:")

for i in range(1, 6):
    print(i)

print("While Loop:")

count = 1

while count <= 5:
    print(count)
    count += 1