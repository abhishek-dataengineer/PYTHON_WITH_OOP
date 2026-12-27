from loguru import logger

# Config file: Like Flipkart everytime product's price increasing or decreasing.


# config File formats: (INI file, csv, parquet, json)
   # 1.) INI file:
        # Rules:
              # [section1]
              # key1: value1
              # key2: value2
              
              # [section2]
              # key3: value3
              # key4: value4
              
import configparser
config = configparser.ConfigParser()

config.read("/Users/abhishekkumar/Developer/30_days_Python_Challenge/Python Course/config_file.ini")

bricks_cost = config["raw_materials"]["bricks_cost"]

logger.info(f"{bricks_cost}, type of bricks_cost {type(bricks_cost)}")




def total_no_of_bricks(length, breadth, height):
    no_of_bricks_in_length_side = length * (height * 2)
    total_no_of_bricks_in_length_side = no_of_bricks_in_length_side * 2
    
    no_of_bricks_in_breadth_side = breadth * (height * 2)
    total_no_of_bricks_in_breadth_side = no_of_bricks_in_breadth_side * 2
    
    total_no_of_bricks = total_no_of_bricks_in_length_side + total_no_of_bricks_in_breadth_side
    
    return total_no_of_bricks


def total_cost_for_bricks(config):
    brick_cost = float(config["raw_materials"]["bricks_cost"])
    total_no_of_bricks1 = total_no_of_bricks(15,15,10)
    final_cost = brick_cost * total_no_of_bricks1
    return final_cost
    
result = total_cost_for_bricks(config)
logger.info(f"Total bricks cost to make 1 room {result}")  
