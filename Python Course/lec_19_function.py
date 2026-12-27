from loguru import logger

# Function: If any task is using repetitive and need to run it on ther files as well so we can directly call the function there.

length_of_land = 100
breadth_of_land = 70
def calculate_fencing_cost(length, breadth, cost_per_ft):    #positional args
    circumference = 2 * (length + breadth)
    cost_per_fencing = circumference * cost_per_ft
    return cost_per_fencing

#function call
cost_for_fencing_land = calculate_fencing_cost(length = length_of_land, breadth = breadth_of_land, cost_per_ft = 17)

logger.info(f"fencing cost for land is {cost_for_fencing_land}")



