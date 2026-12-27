from loguru import logger

# Tuple: It is a collection of ordered and immutable elements. 
#          It is defined by using parentheses ().

test_tuple = (1,2,2,45,65,2,32, "True", True, "Manish")
logger.info(test_tuple)
logger.info(type(test_tuple))

# access tuple by using index slicing
logger.info(test_tuple[4:7])


# in method
if 1 in test_tuple:
    logger.info(f"The value is present in the the tuple")
    
    
# count method
logger.info(test_tuple.count(2))

# len method
logger.info(len(test_tuple))

#index method
logger.info(test_tuple.index(2))


# WAP to return entire element as a tuple which can have a list in the tuple inputs
#example:
# Input: test_tuple = ([5,6], [6,7,8,9], [3])
# Output ; (5,6,6,7,8,9,3)

test_tuple1 = ([5,6], [6,7,8,9], [3])
result = ()
for lst in test_tuple1:
    new_var = tuple(lst)
    result = result + new_var
logger.info(result)


# WAP to return a tuple which is exponential of givne two uples as an input
# Examples:
# Input: tuple1 = (10, 2, 3, 5)
#        tuple2 = (3, 6, 4, 3)

# Output = (1000, 64, 81, 125)

tuple1 = (10, 2, 3, 5)
tuple2 = (3, 6, 4, 3)

final_tuple = ()

for i in range(len(tuple1)):
    result = tuple1[i] ** tuple2[i]
    final_tuple = (final_tuple + (result,))
logger.info(final_tuple)