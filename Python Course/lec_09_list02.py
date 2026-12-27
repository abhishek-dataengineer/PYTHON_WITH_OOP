from loguru import logger

# mistry_name = ["Jagmohan", "Rampyare"]
labour_name = ["Ramesh", "Mithilesh", "Ramesh", "Sumesh", 500, 400, 400, 300]

# new_labour = mistry_name + labour_name
# logger.info(new_labour)

#List Slicing -> to access the specific part of the list
logger.info(labour_name[1:])    #results; ['Mithilesh', 'Ramesh', 'Sumesh', 500, 400, 400, 300]

logger.info((labour_name[1:4])) # results: ['Mithilesh', 'Ramesh', 'Sumesh']

logger.info(labour_name[::-1]) #reverse the list -> [300, 400, 400, 500, 'Sumesh', 'Ramesh', 'Mithilesh', 'Ramesh']


# To find the length of the list
logger.info(len(labour_name)) # results: 8


# insert method -> to add the value at the specific index number
labour_name.insert(4, "Ram")
logger.info(labour_name)

labour_name.append("600")
logger.info(labour_name)


# pop method -> to remove the value from the list by using index number
labour_name.pop(4)
logger.info(labour_name)


# wage = labour_name.pop()
# if wage < 500:
#     logger.info("Costly labour charge")



# remove method -> to remove the value from the list by using value name
labour_name.remove("600")
logger.info(labour_name)


# delete method -> delete the entire list value
# del labour_name
# logger.info(labour_name)




labour_name = ["mes", "Mithileh", "Rameh", "Sumeh", 500, 400, 400, 300]

# to update the value
labour_name[0] = "Ramesh"
logger.info(labour_name)

labour_name[1:4] = ["Mithilesh", "Ramesh", "Sumesh"]
logger.info(labour_name)



# Split method -> to split the string into list by using the separator
my_string = "My Home is of 4 BHK"

hash_code = "xyz-abc-123-@1234-78hy"

api_endpoint = "https://portal.azure.com/VMINSTANCE/test-vm/subs_id/aexy-234-mns/getCredential"
results = api_endpoint.split("/")
logger.info(results)
logger.info(results[-1])








    