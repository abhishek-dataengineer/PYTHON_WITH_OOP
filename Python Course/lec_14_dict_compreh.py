from loguru import logger

# Dictionary methods:

labour_with_cost = {"Mahesh": 500, 
           "Ramesh": 400, 
           "Jagmohan": 1000,
           "Rampyare": 800}

#get method: It is used to get the value of the key. It returns None if the key is not found in the dictionary. It is used to avoid KeyError.
logger.info(labour_with_cost.get("Mahesh")) # Results: 500
logger.info(labour_with_cost.get("Suresh")) # Results: None

# pop method: It is used to remove the key_value pair from the dictionary. It returns the value of the key that is removed. It raises KeyError if the key is not found in the dictionary.
logger.info(labour_with_cost.pop("Ramesh")) # Results: 400


# popitem method: It is used to remove the last key_value pair from the dictionary. It returns the key_value pair that is removed. It raises KeyError if the dictionary is empty.
logger.info(labour_with_cost.popitem()) # Results: ('Rampyare',


# update method: It is used to update the value of the key in the dictionary. It takes a dictionary as an argument and updates the value of the key in the dictionary. If the key is not found in the dictionary, it adds the key_value pair to the dictionary.
labour_with_cost.update({"Mahesh": 600, "Suresh": 700})
logger.info(labour_with_cost) # Results: {'Mahesh': 600, 'Jagmohan': 1000, 'Suresh': 700}   

# Best Update method for real time data: It is used to update the value of the key in the dictionary. It takes a dictionary as an argument and updates the value of the key in the dictionary. If the key is not found in the dictionary, it adds the key_value pair to the dictionary. It is used to update the value of the key in the dictionary in real time.
new_dict = {"Mahesh": 600, "Suresh": 700, "Manish": 1200}
final_dict = {** labour_with_cost, **new_dict} # It is used to merge two dictionaries. It takes two dictionaries as an argument and merges them. If there are duplicate keys in the dictionaries, it takes the value of the key from the second dictionary.
logger.info(final_dict) # Results: {'Mahesh': 600, 'Jagmohan
  
  
# clear method: It is used to remove all the key_value pairs from the dictionary. It does not return anything.
# final_dict.clear()
# logger.info(final_dict) # Results: {}


# Dictionary Comprehension: It is a concise way to create a dictionary. It is similar to list comprehension. It is used to create a dictionary from an iterable. It takes an iterable as an argument and returns a dictionary.
squares = {x: x**2 for x in range(1, 11)}
logger.info(squares) # Results: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}


#example:
labour_with_cost = {key: labour_with_cost.get(key) + 100 
                    for key in labour_with_cost}
logger.info(labour_with_cost) 



#example:
labour_with_cost = {key : labour_with_cost.get(key) + 100 
                    if key != "Jagmohan"
                    else labour_with_cost.get(key)
                    for key in labour_with_cost}
logger.info(labour_with_cost) # Results: {'Mahesh': 700, 'Jagmohan': 1100, 'Suresh': 800}



# in method: It is used to check if the key is present in the dictionary or not. It returns True if the key is present in the dictionary, otherwise it returns False.
name = "Abhishek Kumar"
letter_count = {}
for char in name:
    if char in letter_count:
        letter_count[char] += 1
    else:
        letter_count[char] = 1
logger.info(letter_count)   # Results: {'A': 1, 'b': 1, 'h': 1, 'i': 1, 's': 1, 'e': 1, 'k': 2, ' ': 1, 'K': 1, 'u': 1, 'm': 1, 'a': 1, 'r': 1}


        


