from loguru import logger

# Dictionary: It is a collection of key_value pairs.
#             It is unordered, mutable and indexed. It is defined by using curly braces {}.
#             It is also known as associative array or hash map in other programming languages.
#             It is used to store data in key_value pairs. It is also used to store data in a way that it can be accessed by using the key.

# Creating a dictionary
labour_with_cost = {"Mahesh": 500, 
           "Ramesh": 400}
logger.info(labour_with_cost.keys()) # Results: dict_keys(['Mahesh', 'Ramesh'])
logger.info(labour_with_cost.values()) # Results: dict_values([500, 400])
logger.info(labour_with_cost.items()) # Results: dict_items([('Mahesh', 500), ('Ramesh', 400)])


# Update or Add the Value in the dictionary
labour_with_cost["Jagmohan"] = 1000
labour_with_cost["Rampyare"] = 800
logger.info(labour_with_cost)


# Method 1: Iterate on the dictionary to get keys only
for abc in labour_with_cost:
    logger.info(abc)        # Results: Mahesh, Ramesh, Jagmohan, Rampyare
    

# Method 2Iterate on the dictionary to get keys and values only
for name in labour_with_cost:
    logger.info(f"{name}, {labour_with_cost[name]}")  # Results: Mahesh, 500, Ramesh, 400, Jagmohan, 1000, Rampyare, 800


# Method 3: Iterate on the dictionary to get keys and values.
for key, value in labour_with_cost.items():
    logger.info(f"{key}, {value}")   # Results: Mahesh, 500, Ramesh, 400, Jagmohan, 1000, Rampyare, 800
    


# Find out the labour who is charging more than 500.
for key, value in labour_with_cost.items():
    if value > 500:
        logger.info(f"{key} is charging more than 500 and actual charged is {value}")   # Results: Jagmohan is charging more than 500 and actual charged is 1000, Rampyare is charging more than 500 and actual charged is 800






