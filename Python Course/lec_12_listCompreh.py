from loguru import logger


number_list = [1,2,3,4,5,6,7,8,9,10]
#output: new_list = [2,4,6,8,10]

new_list = []
for number in number_list:
    if number % 2 == 0:
        new_list.append(number)
        logger.info(new_list)
    else:
        logger.info(f"{number} is odd number")
        

# List Comprehension: It is a one line code to create a new list from the existing list. It is more efficient and faster than the for loop.
new_list_comprehension = [number for number in number_list if number % 2 == 0]
logger.info(new_list_comprehension)
