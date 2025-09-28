

import pandas as pd
from faker import Faker
from loguru import logger
import random
import os
import openpyxl


data = {
    "Name":["Talha",None,"Ali","Afridi","Noman","Salman","Khan","Hasseb","Waleed"],
    "Age":[23,42,23,42,43,53,None,23,75],
    "Salary":[None,None,34400,340000,44000,34000,65000,65000,34000],
    "Profession":["enginner","medical","arts",None,"teacher","software","medical","arts","software"]
}

newdata = pd.DataFrame(data)
logger.debug(newdata)
logger.debug(newdata.isnull())

logger.debug(newdata)

# handle nul data

newdata["Name"].fillna("Wali Ahmad Khan",inplace=True)
newdata["Age"].fillna(newdata["Age"].mean(),inplace=True)
newdata["Salary"].fillna(newdata["Salary"].median(),inplace=True)
newdata["Profession"].fillna("Kabari",inplace=True)

# newdata.fillna(0,inplace=True)
logger.debug(newdata)


# delete null data

# newdata.dropna(inplace= True)
# logger.debug(newdata)

# newdata["Name"][1] = "Afridi Khan Shah Cder"
# logger.debug(newdata)