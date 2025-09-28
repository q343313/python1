


import pandas as pd
import openpyxl
import random
from loguru import logger



data  = {
    "Name":["Talha","Wlai","Afridi","Kahn","Ali","Hali","Ali","Talha"],
    "Age":[34,53,23,43,54,32,54,34],
    "Email":["03182586785","03121586785","03182906785","03188786785","03187686785","03134586785","03187686785","03182586785"],
    "Salary":[20000,45000,32000,50000,30000,53000,23000,67000],
}

data2 = {
    "Name":["Talha","Hassan","Hasseb"],
    "Age":[34,232,321],
    "Password":[444545,3434334,232234],
    "Salary":[50000,50000,50000]
}

newdata2 = pd.DataFrame(data2)
newdata = pd.DataFrame(data)
logger.debug(newdata)

logger.debug(newdata2)

# alldata = pd.merge(newdata,newdata2,how="inner",on=["Name","Age"])
# alldata = pd.merge(newdata,newdata2,how="outer",on=["Name","Age"])
alldata = pd.merge(newdata,newdata2,how="cross",on=["Name","Age"])
# alldata = pd.merge(newdata,newdata2,how="left",on=["Name","Age"])
# alldata = pd.merge(newdata,newdata2,how="right",on=["Name","Age"])
logger.debug(alldata)




# aggregation and group data
# groupdata = newdata.groupby(["Name","Age","Email"])["Salary"].sum()
# logger.debug(f"\n{groupdata}")