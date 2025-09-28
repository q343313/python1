

from loguru import logger
import pandas as pd
import random
from faker import Faker


# data = {
#     "Name":["Talha",None,"Wali","Khan"],
#     "Age":[76,53,54,73],
#     "Salary":[2000,30000,43000,None]
# }

# newdata = pd.DataFrame(data)
# logger.debug(newdata)


# data = {
#     "Name":["Talha","Ali","Talha","Khan"],
#     "Age":[54,53,54,73],
#     "Salary":[2000,30000,43000,None]
# }

data = {
    "userid":[1,2,3,4],
    "Name":["Talha","Ali","Wali","Khan"],
    "Age":[54,53,54,73],
    "Salary":[2000,30000,43000,6000]
}

depositdata = {
    "userid":[1,2,3,4],
    "deposit":[1200,2300,4300,5400],
    "withdraw":[800,3200,1230,540],
}

logger.debug(depositdata)
depositdata["total"] = [val - depositdata["withdraw"][idx] & val + depositdata["deposit"][idx] for  idx,val in enumerate(data["Salary"])]
logger.debug(depositdata)


newdata = pd.DataFrame(data)
logger.debug(newdata)

depostdataframe = pd.DataFrame(depositdata)

mergeddata = pd.merge(newdata,depostdataframe,how="inner",on="userid",)
logger.debug(f"\n{mergeddata}")

newuserdata = {
    "userid":[6,7,8,9],
    "Name":["Sharukh","Asiish","Wahed","lies"],
    "Age":[43,54,75,34],
    "Salary":[2000,5000,7000,5000],
    "deposit":[800,300,100,510],
    "withdraw":[400,400,150,140],
    "total":[2400,4900,6950,5370]
}

newuserdataframe = pd.DataFrame(newuserdata)
logger.debug(newuserdataframe)

concatalldata = pd.concat([mergeddata,newuserdataframe],join="inner",names="userid")
logger.debug(concatalldata)



# salary =[20000,50000,700000,5000]
# deposit = [8000,3300,1300,5100]
# withdraw =[4322,4200,1530,1540]
# total = pd.Series(salary) + pd.Series(deposit)
# newtotal = total - pd.Series(withdraw)
# logger.debug(newtotal)

# total = []
# for i in range(len(depositdata["deposit"])):
#     total.append(data["Salary"][i] + depositdata["deposit"][i] - depositdata["withdraw"][i]  )

# logger.debug(total)
# logger.debug(depositdata)




# # groupdata = newdata.groupby(by="Age")["Salary"].sum()
# groupdata = newdata.groupby(by=["Name","Age"])["Salary"].count()
# groupdata = newdata.groupby(by=["Name","Age"])["Salary"].max()
# groupdata = newdata.groupby(by=["Name","Age"])["Salary"].mean()
# groupdata = newdata.groupby(by=["Name","Age"])["Salary"].sum()
# logger.debug(groupdata)


# newdata["Age"] = newdata["Age"].interpolate(method="linear",limit_direction="backward")
# logger.debug(newdata)
# newdata["Salary"] = newdata["Salary"].interpolate(method="linear")
# logger.debug(newdata)

# newdata["Name"].fillna("Talha Afridi Coder",inplace=True)
# logger.debug(newdata)

# newdata["Age"].fillna(newdata["Age"].mean(),inplace=True)
# logger.debug(newdata)

# newdata.fillna("Lalal",inplace=True)
# newdata.fillna({"Name":"AliKhan","Age":100,"Salary":900000},inplace=True)
# logger.debug(newdata)

# logger.debug(newdata.isnull())
# logger.debug(newdata.notnull())
# newdata.dropna(how="any",inplace=True)
# logger.debug(newdata)



# newdata.drop(columns="Salary",inplace=True)
# logger.debug(newdata)

# newdata["Age"]  = [30,40,50,60]
# logger.debug(newdata)


# newdata.loc[0,"Name"] = "Talha Afridi Coder"
# logger.debug(newdata)

# newdata.insert(0,"Userid",[9,8,7,6])
# logger.debug(f"\n{newdata}")

# newlist = []
# for val in data["Age"]:
#     if val > 20 and val < 40:
#         newlist.append("Good")
#     elif val > 40 :
#         newlist.append("Best")        
    
#     else :
#         newlist.append("Bad")

# newdata["perfom"] = newlist

# logger.debug(newdata)

# logger.debug(newdata["Age"])
# logger.debug(type(newdata["Age"]))

# logger.debug(newdata.shape)
# logger.debug(newdata.columns)

# filterdata = newdata[newdata["Age"] > 50]
# logger.debug(filterdata)
# filterbytw = newdata[(newdata["Age"] > 50) | (newdata["Salary"] > 50000)]
# filterbytw = newdata[(newdata["Age"] > 50) & (newdata["Salary"] > 50000)]
# logger.debug(filterbytw)




# logger.debug(newdata.head(1))
# logger.debug(newdata.tail(1))
# logger.debug(newdata.describe())

# agemaens = sum(newdata["Age"])/len(newdata["Age"])
# allmeans = newdata["Age"].mean()
# logger.debug(agemaens)
# logger.debug(allmeans)
# age25 = newdata["Age"].quantile(0.25)
# age50 = newdata["Age"].quantile(0.50)
# age75 = newdata["Age"].quantile(0.75)
# logger.debug(age25)
# logger.debug(age50)
# logger.debug(age75)

# newdata.to_excel("new.xlsx")
# newdata.to_json("new.json")
# newdata.to_csv("new.csv")

# exceldata = pd.read_excel("new.xlsx")
# jsondata = pd.read_json("new.json")
# csvdata  = pd.read_csv("new.csv")
# logger.debug(exceldata)
# logger.debug(csvdata)
# logger.debug(jsondata)




# create data frame
# data save in file like csv json xlsx
# read the file data 
# describe the data and find the means of data
# read the head and tail
# raed only filter coloum 
# filter the rows 
# find shape and coloumn 
# add news coloim 
# insert new coloumn
# updated data
# check null values
# fill nul values
# updated only specific value
# delete coloum
# delete null values
# interpolate null values
# merged data
# concatination the new data
