from loguru import logger

# Error Handling : whenever an error came in the program, so it depend on us like how we handle the error.
#                  If we want to break the program then raise the exception like 404 error and all.

def final_cart_amount(*args, discount=0.1):
    try:

        total_amount = 0
        for amount in args:
            total_amount += amount
        amount_after_discount = total_amount - (total_amount * discount)
        return amount_after_discount
    
    except Exception as e:
        logger.info(e)
        
result = final_cart_amount(1000, 2000, '7000', 12000, discount = 0.5)  #function call, this line will give an error because int and str cannot add, typeError: 7000 is a string value. So resolved it by using try-except.
logger.info(result)  # Output: None

logger.info("Entry in database done. Job Ran Successfully!")







# Other way because as a User you don't want to see None as an Output on the screen like previous code
def final_cart_amount(*args, discount=0.1):
    try:

        total_amount = 0
        for amount in args:
            total_amount += amount
        amount_after_discount = total_amount - (total_amount * discount)
        return amount_after_discount
    
    except NameError:
        logger.info("Variable is not found!")
        raise Exception("Please check the variable Name!")
    
    except TypeError:
        logger.info("Please provide an amount in integer")        
        raise Exception("value provided is not an integer, coming from TypeError")
        
    except Exception as e:
        logger.info("Can not process the cart amount ")

        #raise e
try:       
   result = final_cart_amount(1000, 2000, '7000', 12000, discount = 0.5)  #function call, this line will give an error because int and str cannot add, typeError: 7000 is a string value
   logger.info(result)
except Exception as e:
    logger.info(e)
    #raise e

logger.info("Entry in database done. Job Ran Successfully!")
