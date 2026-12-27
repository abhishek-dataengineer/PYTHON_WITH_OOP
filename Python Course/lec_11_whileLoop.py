from loguru import logger
import time
labour_name = ["Ramesh", "Sumesh", "Mahesh", "Mithilesh"]

iter_variable = 0
while (iter_variable < 4):
    logger.info(labour_name[iter_variable])
    time.sleep(5)
    iter_variable += 1