from loguru import logger
import math

length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
labour_mistry1 = "Jagmohan"
labour_mistry2 = "Rampyare"
is_home = True

# Operator (substraction, power, absolute)
# Calculate the total area of land (multiplication)
area_of_land = length_of_land * breadth_of_land
logger.info(f"Total area of land is: {area_of_land} sq ft")

# calculate the perimeter of land (multiplication & sum)
perimeter_of_land = 2 * (length_of_land + breadth_of_land)
logger.info(f"Perimeter of land is: {perimeter_of_land} ft")

# Modulo operator (15%6) -> if someone ask to write armstrong number code then this operator will be required
logger.info(15%6)

#Floor division (15//6)
logger.info(15//6)

#divison
# Ceiling value (15/6)
logger.info(math.floor(15/7))    # Output: 2
logger.info(math.ceil(15/7))     # Output: 3

#concetanation
first_name = "Abhishek"
last_name = "Kumar"
logger.info(first_name + " " + last_name)


# Type Casting (Explicit -> we do the type cast, and Implicit -> Python internally converts it by own)
#Explicit type casting
a = "25"
b = 10
logger.info(int(a) + b)

#Implict type casting
x = 4.5
y = 10
logger.info(x + y)


# User Input
# length_of_land = input("Enter the length of your Land: ")
# breadth_of_land = input("Enter the breadth of your Land: ")

# By default, input function takes the input in string format, so we need to type cast it into integer
length_of_land = float(input("Enter the length of your Land: "))
breadth_of_land = input("Enter the breadth of your Land: ")
total_area_of_your_land = int(length_of_land * float(breadth_of_land))

logger.info(f"Total area of land is: {total_area_of_your_land} sq ft")



#Absolute operator
total_area_of_your_land = abs(length_of_land * float(breadth_of_land))

logger.info(f"Total area of land is: {total_area_of_your_land} sq ft")