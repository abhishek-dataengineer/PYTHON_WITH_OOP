from loguru import logger

length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
labour_mistry1 = "Jagmohan"
labour_mistry2 = "Rampyare"
is_home = True

length_of_land = int(input("Enter the length of your Land: "))
# If - Else statement
# if length_of_land < 100:
#     logger.info("We cannot build this Home in this much of length")
# else:
#     logger.info("Please provide the correct length of the Land !")


# If - Elif - Else statement
if length_of_land < 100:
    logger.info("We cannot build this Home in this much of length")
    if length_of_land > 80:
        logger.info("You can build a Home of 1 BHK")
    else:
        logger.info("Your land is not having enough space")
    
elif length_of_land > 500:
    logger.info("We can build more than 2 Builidngs")
    
else:
    logger.info("Please provide the correct length of the Land !")
    
    

# Even or odd number
# Step 1: User Input
# Step 2: Divide or module by 2
# step 3: Result store in a variable
# Step 4: check conditonal statement
# Step 5: Return the output

user_number = input('Enter a Number: ')
result = int(user_number)
if result % 2 == 0:
    logger.info(f"{result} is an even number")
else:
    logger.info(f"{result} is an odd number")