
# =====================================
# Python Learning - Day 1
# Topic: Python Operators & Expressions
# =====================================

print("===== ARITHMETIC OPERATORS =====")

a = 20
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // 3)
print("Modulus:", a % 3)
print("Power:", a ** 2)


# =====================================
# COMPARISON OPERATORS
# =====================================

print("\n===== COMPARISON OPERATORS =====")

x = 20
y = 10

print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Greater or Equal:", x >= y)
print("Less or Equal:", x <= y)


# =====================================
# ASSIGNMENT OPERATORS
# =====================================

print("\n===== ASSIGNMENT OPERATORS =====")

num = 10

num += 5
print("After += 5:", num)

num -= 3
print("After -= 3:", num)

num *= 2
print("After *= 2:", num)

num /= 4
print("After /= 4:", num)


# =====================================
# LOGICAL OPERATORS
# =====================================

print("\n===== LOGICAL OPERATORS =====")

age = 26
cgpa = 3.81

print("AND:", age >= 18 and cgpa >= 3.5)
print("OR:", age >= 18 or cgpa >= 4.0)
print("NOT:", not age >= 18)


# =====================================
# MEMBERSHIP OPERATORS
# =====================================

print("\n===== MEMBERSHIP OPERATORS =====")

skills = ["Python", "Machine Learning", "Deep Learning"]

print("Python in skills:", "Python" in skills)
print("Java not in skills:", "Java" not in skills)


# =====================================
# STUDENT RESULT CALCULATOR
# =====================================

print("\n===== STUDENT RESULT CALCULATOR =====")

name = input("Enter student name: ")

math = float(input("Enter Math marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

total = math + science + english
average = total / 3

print("\n----- STUDENT RESULT -----")

print("Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Passed:", average >= 40)


# =====================================
# SIMPLE SHOPPING CALCULATOR
# =====================================

print("\n===== SHOPPING CALCULATOR =====")

product = input("Enter product name: ")

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
discount_percentage = float(input("Enter discount percentage: "))

total_price = price * quantity

discount_amount = total_price * discount_percentage / 100

final_price = total_price - discount_amount

print("\n----- SHOPPING BILL -----")

print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Total Price:", total_price)
print("Discount Amount:", discount_amount)
print("Final Price:", final_price)
print("Final Price above 1000:", final_price > 1000)
