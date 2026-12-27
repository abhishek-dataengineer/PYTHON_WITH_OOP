from loguru import logger


labour_name = ["Mahesh", "Mithilesh", "Ramesh", "Sumesh"]

# Output:
# labour1 is Mahesh
# labour2 is Mithilesh
# labour3 is Ramesh
# labour4 is Sumesh

# Method 1: Using for loop
for name in labour_name:   # it'll iterate over the list one by one.
    logger.info(name)
    

# Method 2: Using range() function in for loop
for names in range(len(labour_name)):
    logger.info(f"labour {names+1} is {labour_name[names]}")
    


    

    




