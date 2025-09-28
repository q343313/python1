

import pandas as pd
from loguru  import logger

import random
from functools import reduce
import openpyxl


data = {
    "Name":["Talha",None,"Ali","Afridi","Noman","Salman","Khan","Hasseb","Waleed"],
    "Age":[23,42,23,42,43,53,24,23,75],
    "Salary":[32200,None,34400,340000,44000,34000,65000,65000,34000],
    "Profession":["enginner","medical","arts","machinical","teacher","software","medical","arts","software"]
}

newdata = pd.DataFrame(data)
logger.debug(newdata)
logger.debug(newdata.isnull())
newdata["Name"][1] = "Afridi Khan Shah Cder"
logger.debug(newdata)


# lis = ["Talha","Afridi","Wali"]

# data = {
#     "Name":["Talha","Wali","Ali","Afridi","Noman","Salman","Khan","Hasseb","Waleed"],
#     "Age":[23,42,23,42,43,53,24,23,75],
#     "Salary":[32200,453000,34400,340000,44000,34000,65000,65000,34000],
#     "Profession":["enginner","medical","arts","machinical","teacher","software","medical","arts","software"]
# }

# newdata = pd.DataFrame(data)
# logger.info(f"Data Frame Data")
# logger.debug(f"\n{newdata}")


# newage = [val for val in newdata["Age"] if val > 40]
# logger.debug(newage)

# for i in range(4):
#     if len(newage) <= 9:
#         newage.append(random.randint(40,60))


# logger.debug(newage)

# newdata["Age"] = newage
# logger.debug(newdata)

# new2col = newdata[["Age","Salary"]]
# allage = newdata[newdata["Age"] > 50]
# allage = newdata[(newdata["Age"] > 50) & (newdata["Salary"] > 60000)]
# fileterlist = newdata[(newdata["Age"] > 70) | (newdata["Salary"] > 60000)]
# logger.debug(allage)
# logger.debug(new2col)
# logger.debug(allage)
# logger.debug(fileterlist)
# # logger.debug(newdata["Age"] > 40)
# # logger.debug(newdata[newdata["Age"] > 50])
# newdata["perform"] = newdata["Salary"] * 0.1
# logger.debug(newdata)

# newdata.insert(0,"UsrId",[9,8,7,6,5,4,3,2,1])

# logger.debug(newdata)
# newdata.update({
#     "Salary":[40000,40000,40000,40000,40000,40000,40000,40000,40000]
# })
# logger.debug(newdata)

# newdata.loc[0,"Age"] = 120
# logger.debug(newdata)

# increat   =  newdata["Salary"]  * (5 / 100)

# newdata.update({
#     "Salary": newdata["Salary"] + increat
# })
# logger.debug(newdata)

# newdata.pop("perform")
# logger.debug(newdata)

# newdata.drop(columns=["Profession"],inplace=True)
# logger.debug(newdata)

# logger.debug(newdata[newdata["Age"] == 42])


# newdata = newdata.update({
#     "Action":["Allow","Not","Delete","Now","New","Why","How","Mony","Kho"]
# })

# logger.debug(newdata)



# logger.debug(newdata["Action"])

# price = 25
# tax = 8
# newyears = 25 * (8 /100)
# logger.debug(newyears)

# newdata.to_excel("employdata.xlsx")
# newdata.to_csv("employdata.csv")
# newdata.to_json("employdata.json")


# readexcel = pd.read_excel("employdata.xlsx")
# readcsv = pd.read_csv("employdata.csv")
# readjson = pd.read_json("employdata.json")
# logger.info("Read Excel files")
# logger.debug(f"\n{readexcel.head(3)}")
# logger.debug(f"Read Csv Files")
# logger.debug(f"\n{readcsv.tail(2)}")
# logger.debug(f"Read Json Files")
# logger.debug(f"\n{readjson}")
# logger.debug(f"Dexcribe Function Work")
# logger.debug(readjson.describe())

# meansage = sum(data["Age"])/len(data["Age"])
# meanssalary = sum(data["Salary"])/len(data["Salary"])
# logger.debug(f"Means of age : {meansage}")
# logger.debug(f"Means of Salary : {meanssalary}")
# minage = min(data["Age"])
# minsalary = min(data["Salary"])
# maxage = max(data["Age"])
# maxsalary = max(data["Salary"])
# logger.debug(f"Min Age : {minage}")
# logger.debug(f"Min Salary : {minsalary}")
# logger.debug(f"Max Age : {maxage}")
# logger.debug(f"Max Salary : {maxsalary}")

# age25per = pd.Series(data["Age"]).quantile(0.25)
# age50per = pd.Series(data["Age"]).quantile(0.50)
# age75per = pd.Series(data["Age"]).quantile(0.75)
# salary25per = pd.Series(data["Salary"]).quantile(0.25)
# salary50per = pd.Series(data["Salary"]).quantile(0.50)
# salary75per = pd.Series(data["Salary"]).quantile(0.75)

# logger.debug(f"25% age : {age25per}")
# logger.debug(f"50% age : {age50per}")
# logger.debug(f"75% age : {age75per}")
# logger.debug(f"25% age : {salary25per}")
# logger.debug(f"50% age : {salary50per}")
# logger.debug(f"75% age : {salary75per}")

# logger.debug(newdata.shape)
# logger.debug(type(newdata.shape))
# logger.debug(newdata.columns)
# # # # logger.debug(newdata.rolling())
# logger.debug(pd.Series(data["Age"]))
# logger.debug(pd.Series(data))

# logger.debug(newdata["Age"])
# newlist = [val for val in newdata["Age"] if val > 30]
# addlist = [90,90,90,90]
# thordlist  = newlist + addlist

# # newdata.update()
# logger.debug(thordlist)
# newdata["Age"] = thordlist
# logger.debug(newdata)

# lisgt30 = [val for val in data["Age"] if val > 30 ]
# logger.debug(lisgt30)
# liseven = [val for val in data["Age"] if val % 2 == 0]
# logger.debug(liseven)


# lis3 = pd.DataFrame(lis)

# logger.debug(lis3)

# pf  = pd.read_json("C:/Users/talha/OneDrive/Desktop/python2/all_python/jsonfile/weatherdata.json")
# pw  = pd.read_csv("C:/Users/talha/OneDrive/Desktop/python2/file.csv")
# pe = pd.read_csv("exe.xlsx",index_col=False)
# logger.debug(pf)
# logger.debug(pw)
# logger.debug(pe)

# data = {
#     "Name":["Talha","Afridi","Shah","Waqas","Nawab","Jahangir"],
#     "Age":[23,43,23,33,43,53],
#     "Email":["talha@gmail.com","Afridi@gmail.com","shah@gmail.com","waqas@gmail.com","nawab@gmail.com","jahangir@gmail.com"],
#     "id":[2323,3422,42244,2445,3454,3454]
# }

# pf = pd.DataFrame(data)
# logger.debug(f"\n{pf}")
# print(pf)

# pf.to_csv("file.csv",index=False)
# pf.to_excel("exe.xlsx",index=False)
# pf.to_json("data.json",index=False)

# newdata  = pd.read_excel("bankdata.xlsx")
# logger.debug(newdata.head(4))  # started 4 rows show
# logger.debug(newdata.tail(2))  # ending 4 rows show kari ga
# logger.debug(newdata.head()) # if n is empty they will default show 5 line of starting 
# logger.debug(newdata.tail()) # and 5 line from ending 
# logger.debug(newdata.info())

# newread = pd.read_excel("bankdata.xlsx")
# logger.debug(f"\n{newread}")

# print("\n")


# data = {
#     "Name":["Talha","Afridi","Ilyas","Wahab","Wali","Sahab","Junaid","Sohail"],
#     "Age":[23,43,53,54,64,55,34,43],
#     "Salary":[3000,34300,50000,54000,65000,76000,33000,45500],
#     "Performance Score":[45,78,87,45,65,76,45,76]
# }


# newdata = pd.DataFrame(data)
# logger.debug(f"Data Frame")
# logger.debug(f"\n{newdata}")

# logger.debug(f"\n{newdata.describe()}")


# # means of age
# marns  = sum(data["Age"])
# meanscall = marns/len(data["Age"])
# logger.debug(f"Means of Age : {meanscall}")

# # means of salary
# salary = reduce(lambda x,y:x+y,data["Salary"])
# marnsdata = salary/len(data["Salary"])
# logger.debug(f"Salary Means = {marnsdata}")


# # means of perfomance
# performance = sum(data["Performance Score"])
# means = performance/len(data["Performance Score"])
# logger.debug(f"Means of Performnance : {means}")

# # minimum values of data

# minimumage = min(data["Age"])
# logger.debug(f"Minimum Age : {minimumage}")
# minomunsalary = min(data["Salary"])
# minimumperformance = min(data["Performance Score"])
# logger.debug(f"Minimum salary  : {minomunsalary}")
# logger.debug(f"Minimum Performance : {minimumperformance}")




# # Age 25 50 and 70% quartile
# pfdata = pd.Series(data["Age"])

# percent25 = pfdata.quantile(0.25)
# percent50 = pfdata.quantile(0.50)
# percent75  = pfdata.quantile(0.75)

# logger.debug(f"The 25% Q: {percent25}")
# logger.debug(f"The 50%  : {percent50}")
# logger.debug(f"The 75% Q : {percent75}")

# # Salalry 25 50 75% quartile
# salarydata = pd.Series(data["Salary"])
# persenct25 = salarydata.quantile(0.25)
# persenct50 = salarydata.quantile(0.50)
# persenct70 = salarydata.quantile(0.75)

# logger.debug(f"The 25% Q: {persenct25}")
# logger.debug(f"The 50%  : {persenct50}")
# logger.debug(f"The 75% Q : {persenct70}")

# agedata = data["Age"]

# # [23,43,53,54,64,55,34,43]
# minm25 = [23,34]
# ave25  = [43,43]
# in25 = [53,54]
# hign25 = [55,64]

# high25percent = sum(hign25)/2

# logger.debug(f"High 25% percent : {high25percent}")




# # def feboncachi(n):
# #     if n == -1:
# #         return 1
# #     return feboncachi(n - 1) + (n - 2)


# # print(feboncachi(6))

# # def factorial(n):
# #     if n == 0 or n == 1:
# #         return 1
# #     else:
# #         return factorial(n -1) * n


# # print(factorial(5))


# # def sumall(n):
# #     if n == 0:
# #         return 0
    
# #     else:
# #         return sumall(n -1) + n

# # print(sumall(5))
    