from loguru import logger



names = ["Abhishek", "Manish", "Shyam"]
final_result = ""
for name in names:
    #final_result = final_result + name
    final_result = final_result + " " + name
logger.info(final_result)


# same thing by using Join method: 
final_result = " ".join(names)
logger.info(final_result)


# Questions:   
state_dept_info = [{"state": "Bihar", "department": "IT"},
    {"state": "Delhi", "department": "Marketting"}] 

query = """ select * from (
    select e.employee_name, e.state, e.zip, e.salary, d.department
    from employee_tbl e
    inner join department d
    on e.emp_id = d.emp_id)a
    where salary>100000 """ 

final_filter_condition = []    
for condition in state_dept_info:
    for key, value in condition.items():
        final_filter_condition.append(f"{key} = {value}")
logger.info(final_filter_condition) 

result = " OR ".join(final_filter_condition)
logger.info(result)  

logger.info(query + " AND " + result)    
        
    