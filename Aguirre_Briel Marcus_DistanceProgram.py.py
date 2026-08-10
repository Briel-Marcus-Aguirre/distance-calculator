#Aguirre_Briel Marcus_DistanceProgram.py
import math
#imports the math library
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
#asks for the points, and sets it as its own variable

distance = math.sqrt(pow(x2-x1, 2) + pow(y2-y1, 2))
#the formula that finds the distance

print(f"The distance between the two points is: {distance: .2f}")
#prints it up to two varables only

#Reflection
# The math library hepled me by making my codes shorter because without it this woulpd be very long. If you calculate from scratch it would be long math library helps us to shorten our code.