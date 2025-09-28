

import pandas as pd 
import openpyxl
from loguru import logger
import random

from faker import Faker
import random

fake = Faker()

data = {
    "Name":[fake.name() for val in range(10)],
    "Age":[random.randint(30,80) for val in range(10)],
    "email":[fake.email() for val in range(10)],
    "address":[fake.address() for val in range(10)],
    "salary":[random.randint(40000,60000) for val in range(10)]
}

newdata = pd.DataFrame(data)
logger.debug(newdata)


# head tail first and last rows
logger.debug(newdata.head(3))
logger.debug(newdata.tail(3))
logger.debug(newdata["Age"])
logger.debug(newdata[["Age","salary"]])

# find the shape and colomn the shape return touple of how manay row and colomn 

logger.debug(newdata.shape)
logger.debug(newdata.columns)

# ADD NEW COLOUMN
newdata["performace"] = newdata["salary"] * (0.1 / 100)
logger.debug(newdata)

# aDD NEW COLOUM IN SPECIFIC POSITION

newdata.insert(0,"Userid",[val for val in range(10,0,-1)])
logger.debug(newdata)


# filter rows 

newsage = newdata[newdata["Age"] > 50]
logger.debug(newsage)

logger.debug(newdata[(newdata["Age"] < 50) & (newdata["salary"] > 50000)] )
logger.debug(newdata[(newdata["Age"] < 50) | (newdata["salary"] > 50000)] )

# update coloums 
newsagelist = [val for val in newdata["Age"] if val > 50]
logger.debug(newsagelist)

newsupdatedlist = [random.randint(50,80) for val in range(len(newdata["Age"])) if len(newsagelist) < 10]
logger.debug(newsupdatedlist)

newdata["Age"]  = newsupdatedlist
logger.debug(newdata)

newdata.update({
    "salary":[random.randint(10000,20000) for va in range(10)]
})

logger.debug(newdata)

# updated specific values

newdata.loc[0,"Name"] = "Talha Afridi Coder"
logger.debug(newdata)

# deleted coloumn

newdata.pop("Userid")
logger.debug(newdata)

newdata.drop(columns=["performace","email"],inplace=True)
logger.debug(newdata)


# check data if null or not 

newsdatalist = [fake.phone_number() for val in range(8)]
newsdatalist.append(None)
newsdatalist.append(None)
logger.debug(newsdatalist)

newdata["Phone"] = newsdatalist

logger.debug(newdata)

nullvalue =  newdata.isnull()
logger.debug(nullvalue)
logger.debug(nullvalue.sum())

logger.debug(newdata)
# newdata.dropna(axis=1,inplace=True)
# newdata.dropna(axis=0,inplace=True)
newdata.dropna(inplace=True)
logger.debug(newdata)

# find all the describe method of data
# logger.debug(newdata.describe())

 # find means
# meansage = sum(newdata["Age"]) / len(newdata["Age"])
# meanssalary  = sum(newdata["salary"]) / len(newdata["salary"])
# logger.debug(f"Means Age : {meansage}")
# logger.debug(f"Means Salary : {meanssalary}")


#find percent
# agepercent = pd.Series(newdata["Age"])
# age25 = agepercent.quantile(0.25)
# age50 = agepercent.quantile(0.50)
# age75 = agepercent.quantile(0.75)

# salarypercent = pd.Series(newdata["salary"])
# salary25 = salarypercent.quantile(0.25)
# salary50 = salarypercent.quantile(0.50)
# salary75 = salarypercent.quantile(0.75)

# logger.debug(f"25% Age : {age25}")
# logger.debug(f"50% Age : {age50}")
# logger.debug(f"75% Age : {age75}")

# logger.debug(f"25% salary : {salary25}")
# logger.debug(f"50% salary : {salary50}")
# logger.debug(f"75% salary : {salary75}")


# minage = min(newdata["Age"])
# maxage = max(newdata["Age"])
# minsalary = min(newdata["salary"])
# maxsalary = max(newdata["salary"])
# logger.debug(minage)
# logger.debug(maxage)
# logger.debug(minsalary)
# logger.debug(maxsalary)


# data save in files

# newdata.to_excel("data.xlsx")
# newdata.to_json("data.json")
# newdata.to_csv("data.csv")

# csvdata = pd.read_csv("data.csv")
# logger.debug(csvdata)
# exceldata = pd.read_excel("data.xlsx")
# jsondata = pd.read_json("data.json")
# logger.debug(exceldata)
# logger.debug(jsondata)
