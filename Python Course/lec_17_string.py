from loguru import logger

# String
# name = "Abhishek kumar"
# name1 = 'Abhishek'
# name2 = """Abhishek"""

# logger.info(name)
# logger.info(type(name))

# logger.info(name1, type(name1))
# logger.info(name2, type(name2))

name = "Abhishek kumar"
# counter = 0
# for char in name:
#     print(counter, char)
#     counter += 1
    
print(name[:4]) #Results: Abhi
print(name[2:4]) #Results: hi
print(name[0:8:2]) #Results: Ahse

print(name.count("b")) #Results: 1

print(name.capitalize())
print(name.lower())
print(name.upper())
print(name.islower())
print(name.isupper())

new_name = name.replace("Abhishek", "Manish")
print(new_name)


name1 = "Abhishek kumar "
print(name.rstrip())


name2 = "  'Abhishek kumar'"
print(name2.lstrip())


name3 = " Abhishek kumar "
print(name3.strip())

print(name.swapcase())



name4 = "Manish Abhishek Mohan Ram Sohan"
print(name4.split(" ")) #Results: ['Manish', 'Abhishek', 'Mohan', 'Ram', 'Sohan']

print(name4.endswith("m"))

#or,
lst = []
for name in name4:
    if name.endswith("m"):
        lst.append(name)
    else:
        continue
print(lst)

