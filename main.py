def cflculate_area(base, height):
    return base * height / 2

base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))

area = cflculate_area(base, height)
print(f"The area of the triangle is: {area}")