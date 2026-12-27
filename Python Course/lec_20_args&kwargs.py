from loguru import logger

# positional args
def sum (num1, num2):
    return num1 + num2
final_res1 = sum(2, 3)    
 
 
  
# Arbitary args (*args): means any no. of args can be exist, * means packing and unpacking and it'll convert it into tuple.
def sum (*cost):
    result = 0
    for num in cost:
        result += num
    print(result)
    return result    
result1 = sum(10, 20, 30, 40, 50)
result2 = sum(7, 8, 9, 6, 50, 100, 200)

logger.info(result1)
logger.info(result2)



# Mixed of *args and Defualt args:
def final_cart_amount(*args, discount=0.1):
    total_amount = 0
    for amount in args:
        total_amount += amount
    amount_after_discount = total_amount - (total_amount * discount)
    return amount_after_discount
result = final_cart_amount(1000, 2000, 7000, 12000, discount = 0.5)  #function call
logger.info(result)

 
   
# Keyword args (**kwargs): means key-value     
# def generic_logging(**kwargs):
#     for key, value in logging.items():
#         print(key, value)
#     return key, value
    
# func_call = generic_logging(status = "SUCCESS", Status_code = 200, message = "Ran Successfully") # May be other developer gives this args in different order so that's why we use *kwargs

# logger.info(func_call)
    


# Default args: 
def sum(num1, num2, count=0):
    return num1 + num2
final_res = sum(2, 3)
