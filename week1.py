import math

def area_rectangle(length, width):
    return length * width

def area_circle(radius):
    return math.pi * radius * radius

def area_square(side):
    return side * side

def area_triangle(base, height):
    return 0.5 * base * height


# Example usage
print("Area of Rectangle:", area_rectangle(5, 3))
print("Area of Circle:", area_circle(4))
print("Area of Square:", area_square(6))
print("Area of Triangle:", area_triangle(8, 5))
