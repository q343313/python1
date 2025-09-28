

import pandas as pd
from faker import Faker
import random
from loguru import logger
import openpyxl


# data = pd.DataFrame({
#     "Name":["Talha","Wali",None,"Ali"],
#     "Age":[23,53,34,None],
#     "Salary":[None,32000,54000,34000]
# })


data = pd.DataFrame({
    "userid":[1,2,3,4],
    "Name":["Talha","Wali","Talha","Ali"],
    "Age":[23,53,34,None],
    "Salary":[None,32000,54000,34000]
},index=["A","B","C","D"])

logger.debug(data)

# data["Age"].fillna(data["Age"].mean(),inplace=True)
# data["Salary"].fillna(data["Salary"].mean(),inplace=True)
# data["Name"].fillna("Coder",inplace=True)

data["Age"] = data["Age"].interpolate(method="linear",limit_direction="both")
data["Salary"] = data["Salary"].interpolate(method="linear",limit_direction="both")

data["perform"]  = data["Age"] * 0.5
logger.debug(data)

userdeposit = pd.DataFrame({
    "userid":[1,2,3,4],
    "deposit":[2000,3000,42000,2000],
    "withdraw":[1200,2100,2200,1200]
})

logger.debug(userdeposit)

alldatamerged = pd.merge(data,userdeposit,how="inner",on="userid")
logger.debug(alldatamerged)

moredata = pd.DataFrame({
    "userid":[5,6,7],
    "Name":["Nouman","Usoma","wla"],
    "Age":[13,42,54,],
    "Salary":[32000,54000,34000],
     "deposit":[3000,42000,2000],
    "withdraw":[2100,2200,1200]
},index=["E","F","G"])


fulldataconcat = pd.concat(objs=[alldatamerged,moredata],sort=True)
fulldataconcat["perform"] = fulldataconcat["Age"] * 0.5
logger.debug(fulldataconcat)

logger.debug(fulldataconcat["Age"])
logger.debug(fulldataconcat[fulldataconcat["Age"] > 50])
logger.debug(logger.debug(fulldataconcat[(fulldataconcat["Age"] > 50) | (fulldataconcat["Salary"] > 50000)]))
fulldataconcat["total"] = fulldataconcat["Age"].apply(lambda x:x*2 if x> 30 else x)
logger.debug(fulldataconcat)

logger.debug(fulldataconcat.query("Age > 50 & Salary < 50000"))
groupdata = fulldataconcat.groupby(by=["Name"],sort=True).agg(["mean","sum","count"])
logger.debug(groupdata)

fulldataconcat.drop_duplicates(inplace=True)
logger.debug(fulldataconcat)

# fulldataconcat.sort_index(inplace=True)
# logger.debug(fulldataconcat)


# data.sort_values(by="Name",inplace=True,ascending=True)
# logger.debug(data)

# groupdata = data.groupby(by="Name",sort=True)["Salary"].sum()
# logger.debug(groupdata)



# data.drop(columns="perform",inplace=True)
# logger.debug(data)

# data.loc[0,"Name"] = "Talha Afridi Coder"
# logger.debug(data)

# logger.debug(data["Age"].fillna(data["Age"].mean()))
# logger.debug(data["Salary"].fillna(data["Salary"].mean()))
# logger.debug(data["Name"].fillna("Coder"))

# logger.debug(data.fillna({"Name":"Mehmmod","Age":100,"Salary":100000}))

# logger.debug(data.dropna())

# logger.debug(data.isnull())
# logger.debug(data.isna())
# logger.debug(data.fillna("Talha Afridi"))

# logger.debug(data.head(2))
# logger.debug(data.tail(1))
# logger.debug(data.index)
# logger.debug(data.iloc[0])

# logger.debug(data.columns)
# logger.debug(data.shape)
# logger.debug(data.describe())
# agemaens = sum(data["Age"])/len(data["Age"])
# logger.debug(agemaens)
# minage = min(data["Age"])
# maxage = max(data["Age"])
# logger.debug(minage)
# logger.debug(maxage)
# logger.debug(data["Age"].quantile(0.25))
# logger.debug(data["Age"].quantile(0.50))
# logger.debug(data["Age"].quantile(0.75))
# logger.debug(data["Age"].mean())


# data.to_excel("all.xlsx")
# data.to_csv("all.csv")
# data.to_json("all.json")

# csvdata = pd.read_csv("all.csv")
# exceldata  = pd.read_excel("all.xlsx")
# jsondata = pd.read_json("all.json")
# logger.debug(csvdata)
# logger.debug(exceldata)
# logger.debug(jsondata)
