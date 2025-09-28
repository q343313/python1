
import pandas as pd
from faker import Faker
from loguru import logger
import random
import os
import openpyxl


data = {
    "Name":["Talha","Khan","Ali","Afridi","Talha","Salman","Khan","Hasseb","Waleed"],
    "Age":[23,42,23,42,43,53,None,23,75],
    "Salary":[None,None,34400,340000,44000,34000,65000,65000,34000],
    "Profession":["enginner","medical","arts",None,"teacher","software","medical","arts","software"]
}

newdata = pd.DataFrame(data)
# logger.debug(newdata)
# logger.debug(newdata.isnull())

# logger.debug(newdata)



# fill value with interproute values

newdata["Age"] = newdata["Age"].interpolate(method="linear")
newdata["Salary"]  = newdata["Salary"].interpolate(method="linear",limit_direction="both")
logger.debug(newdata)

# groupdata = newdata.groupby("Age")["Salary"].sum()
groupdata = newdata.groupby(["Age","Name"])["Salary"].sum()
logger.debug(groupdata)

# namegroup = newdata.groupby("Name")["Salary"].sum()
# namegroup2 = newdata.groupby("Name")["Salary"].max()
# namegroup1 = newdata.groupby("Name")["Salary"].mean()
# logger.debug(namegroup)
# logger.debug(namegroup2)
# logger.debug(namegroup1)



# newdata.drop(columns=["Profession"],inplace=True)
# logger.debug(newdata)

# newdata.sort_values(["Name","Salary"],inplace=True,ascending=False)
# newdata.sort_values(by="Name",inplace=True,ascending=False)
# newdata.sort_values(by=["Name","Age"],inplace=True,ascending=[True,False])
# logger.debug(newdata)

# newageser = newdata["Age"]
# alldata = newdata.aggregate(pd.Series(newageser))
# logger.debug(alldata)

print(bin(8))


# logger.debug(newdata)

# fill all value with different value

# newdata["Age"].fillna(newdata["Age"].mean(),inplace=True)
# newdata["Profession"].fillna("Cricket",inplace=True)
# logger.debug(newdata)


# # add all null values with same value 
# newdata.fillna(0,inplace=True)
# logger.debug(newdata)


# interdata = {
#     "Name":["Talha","Wali","Ali","Khan","Aga"],
#     "Age":[10,None,30,None,50]
# }

# alldata  = pd.DataFrame(interdata)

# logger.debug(alldata)

# alldata["Age"] = alldata["Age"].interpolate(method="linear",inplace=True)
# logger.debug(alldata)
