

import pandas as pd
import random
import os
import openpyxl
from loguru import logger

# data = pd.DataFrame({
#     "Name":["Talha","Afridi","Wali","Kali"],
#     "Age":[23,54,65,75]
# },index=["a","b","c","d"])

data = pd.DataFrame({
    "userid":[1,2,3,4],
    "Name":["Talha","Afridi",None,"Kali"],
    "Age":[None,54,65,75]
})

logger.debug(data)
data["Age"] = data["Age"].interpolate(method="linear",limit_direction="both")
data["Name"].fillna("Talha Afridi Coder",inplace=True)
logger.debug(data)

moredata = pd.DataFrame({
    "userid":[1,2,3,4,5],
    "Salary":[2000,3000,4000,5000,4000],
    "perform":[20,40,50,30,40]
})

logger.debug(moredata)

adddata = pd.DataFrame({
    "userid":[5,6,7,8],
    "Name":["Nomi","Shah","Khan","Hani"],
    "Age":[20,54,65,75],
    "Salary":[3000,4000,5000,4000],
    "perform":[40,50,30,40]
})

mergeddata = pd.merge(data,moredata,how="inner",on="userid")
logger.debug(adddata)

alldata = pd.concat(objs=[mergeddata,adddata])
logger.debug(alldata)

logger.debug(alldata.sort_values(by="Name"))
logger.debug(alldata.sort_index())


# mergeddata1 = pd.merge(data,moredata,how="outer",on="userid")
# mergeddata2 = pd.merge(data,moredata,how="left",on="userid")
# mergeddata3 = pd.merge(data,moredata,how="right",on="userid")
# logger.debug(mergeddata)
# logger.debug(mergeddata1)
# logger.debug(mergeddata2)
# logger.debug(mergeddata3)



# logger.debug(data["Age"].ndim)
# logger.debug(data["Age"].size)
# logger.debug(data["Age"].shape)
# logger.debug(data["Age"].dtype)
# logger.debug(data["Age"].name)

# logger.debug(data.rename(columns={"Name":"NM"}))

# data["Age"].fillna(100,inplace=True)
# data["Name"].fillna("Talha Afridi Coder",inplace=True)
# logger.debug(data)

# logger.debug(data.isnull())
# logger.debug(data.isna())
# logger.debug(data.dropna())
# logger.debug(data.fillna("Talha"))
# logger.debug(data.fillna({"Name":"Nouman","Age":100,"Salary":10000}))

# data["Salary"] = data["Age"].apply(lambda x:x*100 if x < 50 else x * 50)
# logger.debug(data)

# data.loc["c","Name"] = "Talha"
# logger.debug(data)

# groupdata = data.groupby(by=["Name"],sort=True)["Age"].sum()
# groupdata1 = data.groupby(by=["Name"],sort=True)["Age"].agg(["sum","count","mean","median"])
# groupdata2 = data.groupby(by=["Name"],sort=True)["Age"].mean()

# logger.debug(groupdata)
# logger.debug(groupdata1)
# logger.debug(groupdata2)

# data["Salary"] = data["Age"] * 100
# logger.debug(data)

# data["Name"] = ["Talha Afridi","wali khan","Nouman ali","Wahaj"]
# logger.debug(data)

# logger.debug(data.drop(columns="Salary"))
# logger.debug(data.pop("Age"))
# logger.debug(data.update({"Name":["tal","hal","wal","nal"]}))

# logger.debug(data.describe())

# logger.debug(data["Age"].mean())
# logger.debug(sum(data["Age"])/len(data["Age"]))
# logger.debug(data["Age"].min())
# logger.debug(data["Age"].max())
# logger.debug(data["Age"].quantile(0.25))
# logger.debug(data["Age"].quantile(0.50))
# logger.debug(data["Age"].quantile(0.75))
# logger.debug(data["Age"].std())

# logger.debug(data.dtypes)
# logger.debug(data["Age"].dtype)
# logger.debug(data["Age"].astype(float))

# logger.debug(data.shape)
# logger.debug(data.columns)
# logger.debug(data.index)
# logger.debug(data.iloc[1])
# logger.debug(data.size)

# if "Talha".lower() in list(map(str.lower,data["Name"])):
#     logger.debug("Yes Found")

# else :
#     logger.debug("Not Found")

# data.to_excel("data.xlsx")
# data.to_csv("data.csv")
# data.to_json("data.json")

# exceldata = pd.read_excel("data.xlsx")
# csvdata = pd.read_csv("data.csv")
# jsondata = pd.read_json("data.json")

# logger.debug(f"\n{exceldata}")
# logger.debug(f"\n{jsondata}")
# logger.debug(f"\n{csvdata}")
