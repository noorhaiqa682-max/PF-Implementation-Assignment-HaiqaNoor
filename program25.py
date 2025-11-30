# input the sides of triangle
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Calculate semi-perimeter
s =( a + b + c) / 2
print("semi perimeter = ",s)

#Calculate area by formula
area = (s*(s-a)*(s-b)*(s-c))** 0.5
print("Area = ", area)

# Rounded area to two decimal places
print("Area = ", round(area,2))