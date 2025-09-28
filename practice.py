


import pandas as pd
from loguru import logger
import os
from faker import Faker

# Bank Profile DataFrame

profiledata = pd.DataFrame({
    "userid":[33,34,35,36,37,38,39,40],
    "Name":["Talha","Wali","Ali","Nouman","Azlan","Hubaib","Waras","Hasseb"],
    "Salary":[20000,32000,33000,43000,54000,32000,54000,65000]
})

historydata = pd.DataFrame({
    "userid":[36,37,38,39,40,33,34,35],
    "deposit":[2000,5000,2000,5400,1200,7600,8000,6000],  
    "withdraw":[2430,5200,3000,3400,4200,5600,6000,6000],  
})


alldata = pd.merge(profiledata,historydata,how="inner",on="userid")
# alldata = pd.merge(profiledata,historydata,how="outer",on="userid")
# alldata = pd.merge(profiledata,historydata,how="left",on="userid")
# alldata = pd.merge(profiledata,historydata,how="right",on="userid")
# alldata = pd.merge(profiledata,historydata,how="right",on="userid")
# alldata = pd.merge(profiledata,historydata,how="cross")
logger.debug(f"\n{alldata}")

# Add News User Or Concatnita new data

newdata = pd.DataFrame({
    "userid":[54,55],
    "Name":["Coder","Developer"],
    "Salary":[600000,900000],
    "deposit":[50000,70000],
    "withdraw":[430000,340000]
})

develperdata = pd.concat([alldata,newdata],ignore_index=True)
logger.debug(develperdata)