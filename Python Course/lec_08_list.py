from loguru import logger

length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
# labour_mistry1 = "Jagmohan"
# labour_mistry2 = "Rampyare"
is_home = True


# List: Collection of same and different data types.
#       It is stored in continuous memory Allocation in RAM and it can be accessed by index number (indexing starts from 0).        
#       It is ordered and mutable (we can change the value of list)

# Create a list
mistry_name = ["Jagmohan", "Rampyare"]
labour_name = ["Ramesh", "Mithilesh", "Ramesh", "Sumesh"]

# Access the value from the list by using +ve indexing
logger.info(f"First labour name is: {labour_name[0]}")


# Access the value from the list by using -ve indexing
logger.info(f"First labour name is: {labour_name[-1]}")


# List Methods:
# Append method -> to add the value at the end of the list
labour_name.append("Ram")

# extend method -> to add the multiple values at the end of the list
labour_name.extend(["Shyam", "Abhishek", "Kumaresh"])

#insert method -> to add the value at the specific index number
labour_name.insert(0, "Pandey")

logger.info(labour_name)


# Multidimensional List -> List inside the list
mistry_with_cost = [["Jagmohan", 1000], ["Rampyare", 500]]

# Access the value from the multidimensional list
logger.info(mistry_with_cost[0])
# logger.info(mistry_with_cost[0][0])
logger.info(f"Mistry '{mistry_with_cost[0][0]}' is charging {mistry_with_cost[0][1]} per day")
# logger.info(mistry_with_cost[0][1])
logger.info(f"Mistry '{mistry_with_cost[1][0]}' is charging {mistry_with_cost[1][1]} per day")

logger.info(mistry_with_cost[1])
logger.info(mistry_with_cost[1][0])
logger.info(mistry_with_cost[1][1])

