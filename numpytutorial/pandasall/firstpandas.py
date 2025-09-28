

import pandas as pd
from loguru import logger
from faker import Faker
import openpyxl
import random


data = pd.DataFrame({
    "userid":[1,2,3,4],
    "Name":["Talha","wali","Talha","Nomi"],
    "Age":[23,43,53,54],
    "Salary":[23000,43000,50000,60000]
})
logger.debug(data)

moreinfor = pd.DataFrame({
    "userid":[1,2,3,4,5],
    "deposit":[2300,2100,1200,4500,5211],
    "withdraw":[20000,30000,53000,50000,540]
})

alldata = pd.merge(data,moreinfor,how="inner",on="userid")

adddata = pd.DataFrame({
    "userid":[5,6,7,8],
    "Name":["Nomi",None,"Sali","Hali"],
    "Age":[13,43,63,34],
    "Salary":[2300,None,5000,60200],
    "deposit":[200,210,1200,4500],
    "withdraw":[None,3000,5000,5000]
})
fulldata = pd.concat(objs=[alldata,adddata],ignore_index=True)
logger.debug(fulldata)

# logger.debug(fulldata.dropna())
fulldata["Age"] = fulldata["Age"].interpolate(method="linear")
fulldata["Salary"] = fulldata["Salary"].interpolate(method="linear")
fulldata["Name"].fillna("Talha Afridi",inplace=True)
fulldata["withdraw"] = fulldata["withdraw"].interpolate(method="linear")
logger.debug(fulldata)

fulldata["perform"] = fulldata["Age"].apply(lambda x:x*2 if x <50 else  x)
logger.debug(fulldata)


# fulldata["Name"].fillna("Talha Afridi Coder",inplace=True)
# fulldata["Age"].fillna(fulldata["Age"].mean(),inplace=True)
# fulldata["withdraw"].fillna(fulldata["withdraw"].mean(),inplace=True)
# fulldata["Salary"].fillna(fulldata["Salary"].min(),inplace=True)
# logger.debug(fulldata)

# logger.debug(fulldata.isna())
# logger.debug(fulldata.isnull())

# logger.debug(fulldata.fillna(value={"Name":"Mehmood","Salary":100000,"withdraw":230}))

# alldata = pd.merge(data,moreinfor,how="inner",on="userid")
# alldata = pd.merge(data,moreinfor,how="left",on="userid")
# alldata = pd.merge(data,moreinfor,how="right",on="userid")

# logger.debug(alldata)

# newgroupdata = data.groupby(by=["Name"],sort=True)["Salary"].sum()
# newgroupdata = data.groupby(by=["Name"],sort=True)["Salary"].agg(["count","sum"])
# logger.debug(newgroupdata)



# logger.debug(data.sort_values(by="Age",ascending=False))

# logger.debug(data["Age"])

# logger.debug(data[data["Age"]> 50])
# logger.debug(data[(data["Age"]> 50) | (data["Salary"] > 50000)])
# logger.debug(data[(data["Age"]> 50) & (data["Salary"] > 50000)])


# logger.debug(data.describe())

# agemaens = sum(data["Age"])/len(data["Age"])
# logger.debug(agemaens)
# logger.debug(data["Age"].mean())
# logger.debug(data["Age"].quantile(0.25))
# logger.debug(data["Age"].quantile(0.50))
# logger.debug(data["Age"].quantile(0.75))
# logger.debug(data["Age"].max())
# logger.debug(data["Age"].min())

# logger.debug(data.index)
# data.drop(columns="Salary",inplace=True)
# logger.debug(data)

# data.loc[0,"Name"]  = "Talha Afridi Coder"
# logger.debug(data)

# data.update({"Name":[Faker().name() for val in range(4)]})
# logger.debug(data)

# data["perform"] = data["Age"] * 0.5
# logger.debug(data)

# data["Salary"] = [random.randint(1000,100000) for val in range(4)]

# logger.debug(data)

# data.rename(columns={"Name":"Nm"},inplace=True)
# logger.debug(data)

# logger.debug(data.shape)
# logger.debug(data.columns)
# logger.debug(data.head(2))
# logger.debug(data.tail(2))
# logger.debug(data.iloc[0])


# data.to_excel("data.xlsx")
# data.to_json("data.json")
# data.to_csv("data.csv")

# exceldata = pd.read_excel("data.xlsx")
# csvdata = pd.read_csv("data.csv")
# jsondata = pd.read_json("data.json")

# logger.debug(exceldata)
# logger.debug(jsondata)
# logger.debug(csvdata)