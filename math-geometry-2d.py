import os
import sys
import time

def slow_print(text, speed=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

while True:

    os.system('cls')

    slow_print("Hello in Math Geometry")
    slow_print("What do you want to calculate?")
    slow_print("0. Exit")
    slow_print("1. Perimeter of Square")
    slow_print("2. Perimeter of a Rectangle")
    slow_print("3. Area of Square")
    slow_print("4. Area of a Triangle")
    slow_print("5. Area of Trapezoid")
    slow_print("6. Area of a Circle")
    slow_print("7. Circumference of Circle")

    user_formula = input("formula number: ")

    if user_formula == "1":
        size_side = float(input("Enter the size of one side of the square: "))
        perimeter = 4 * size_side
        slow_print(f"The perimeter of the square is: {perimeter}")
        time.sleep(2)

    elif user_formula == "2":
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        perimeter = 2 * (length + width)
        slow_print(f"The perimeter of the rectangle is: {perimeter}")
        time.sleep(2)

    elif user_formula == "3":
        size_side = float(input("Enter the size of one side of the square: "))
        area = size_side ** 2
        slow_print(f"The area of the square is: {area}")
        time.sleep(2)

    elif user_formula == "4":
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        area = 0.5 * base * height
        slow_print(f"The area of the triangle is: {area}")
        time.sleep(2)

    elif user_formula == "5":
        base1 = float(input("Enter the length of the first base of the trapezoid: "))
        base2 = float(input("Enter the length of the second base of the trapezoid: "))
        height = float(input("Enter the height of the trapezoid: "))
        area = 0.5 * (base1 + base2) * height
        slow_print(f"The area of the trapezoid is: {area}")
        time.sleep(2)

    elif user_formula == "6": 
        radius = float(input("Enter the radius of the circle: "))
        area = 3.14 * radius ** 2
        slow_print(f"The area of the circle is: {area}")
        time.sleep(2)

    elif user_formula == "7":
        radius = float(input("Enter the radius of the circle: "))
        circumference = 2 * 3.14 * radius
        slow_print(f"The circumference of the circle is: {circumference}")
        time.sleep(2)
        
    elif user_formula == "0":
        break
        
    else:

        slow_print("Invalid formula number. Please try again.")
        time.sleep(2)
        

    