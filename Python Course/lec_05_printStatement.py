#Agenda:
length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
labour_mistry1 = "Jagmohan"
labour_mistry2 = "Rampyare"
is_home = True

# print statement
print(length_of_land, breadth_of_land, bricks_cost_per_piece, labour_mistry1, labour_mistry2, is_home)
print("length of land: ", length_of_land)
print("Labour name: ", labour_mistry1)
print("""
My Home is of 4 BHK
Length of land is 100""")


# Escape sequence
print('My Home is of 4 BHK\nLength of land is 100')


#String formatting
print(f"length of land is '{length_of_land}feet'")


# To check which line is executing or which lie getting failed in huge lines of code as per industry
#from logging import debug, info, warning, error, critical
import logging
logging.basicConfig(format='%(asctime)s, %(msecs)03d %(levelname)-8s [%(filename)s:%(lineno)d] %(message)s', 
                    datefmt = '%Y-%m-%d:%H:%M:%S',
                    level = logging.DEBUG)
logging.info(f"cost of bricks per piece is '{bricks_cost_per_piece}'")



# Or, Shortcut (like instead of logging.basicconfig we can directly use loguru)
from loguru import logger
logger.info(f"cost of bricks per piece is '{bricks_cost_per_piece}'")

