#1
degree = float(input("Input degree: "))
radian = math.radians(degree)
print("Radian:", radian)
print("-"*30)

#2
height = float(input("Height: "))
base1 = float(input("Base, first value: "))
base2 = float(input("Base, second value: "))
area_trapezoid = 0.5 * (base1 + base2) * height
print("Trapezoid area:", area_trapezoid)
print("-"*30)

#3
sides = int(input("Input number of sides: "))
length = float(input("Input the length of a side: "))
area_polygon = (sides * length**2) / (4 * math.tan(math.pi / sides))
print("Area of the polygon is:", area_polygon)
print("-"*30)

#4
base = float(input("Length of base: "))
height_para = float(input("Height of parallelogram: "))
area_parallelogram = base * height_para
print("Parallelogram area:", area_parallelogram)