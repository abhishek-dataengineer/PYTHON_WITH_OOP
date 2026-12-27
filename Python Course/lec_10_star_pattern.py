from loguru import logger

#Questions 1:
# Output: 
# *
# * *
# * * *
# * * * *

for i in range(5):    # 0 to 4 iteration because range is 5
    logger.info(((i+1) * "* "))
    
    

# Questions2: Print all the even numbers from 1 to 100
# Step 1: Loop
# step 2: range(1, 101)
# step 3: check condition if step 2 no%2==0 then even otherwise odd

for i in range(1, 101):
    if i % 2 == 0:
        logger.info(i)
        

# Questions 3: How many times "the" appears in the below paragraph ?
paragraph = """ Ralph Kimball founded the Kimball Group. Since the mid-1980s, he has been the 
data warehouse and business intelligence industry’s thought leader on the dimen
sional approach. He has educated tens of thousands of IT professionals. The Toolkit 
books written by Ralph and his colleagues have been the industry’s best sellers 
since 1996. Prior to working at Metaphor and founding Red Brick Systems, Ralph 
coinvented the Star workstation, the fi rst commercial product with windows, icons, 
and a mouse, at Xerox’s Palo Alto Research Center (PARC). Ralph has a PhD in 
electrical engineering from Stanford University """

# step 1: Assign the paragraph to a variable
# step 2: convert it into list
# step 3: for loop
# step 4: check condition if word is "the"
# step 5: create a count variable before step 1 so if yes increase the count.

count  = 0
paragraph_list = paragraph.split(" ")

for word in paragraph_list:
    if word.lower() == "the":
        count +=1 
logger.info(f"count of 'the' in the paragraph is {count}")



 
# Questions 4: I've a sorted list and need to insert the new value in such a way that after inserting the element list will be sorted.
# lst = [5, 18, 77, 108, 930]
# number_to_insert = 100

# step 1: loop
# step 2: check the number in the list that which index number i need to insert
# step 3: comparison if number is greater or not to insert
# step 4: take a variable before step 1 to store the index number where we need to insert the number.
# step 5: then after that we need to move one element to the right and insert the number at that index.

lst = [5, 18, 77, 108, 930]
number_to_insert = 100

index = 0

for i in lst:
    if i > number_to_insert:
        index = index
        break
    else:
        index += 1
logger.info(index)  # From here we got the which index we need to insert the number


# Now, we need to move element to the right after the this index




    
