

import pandas as pd
from loguru import logger
import random
import os
import openpyxl


data1 = pd.DataFrame({
    "Customid":[1,2,3,4],
    "Name":["Talha","Ali","Wali","Kali"],
})

data2 = pd.DataFrame({
    "Customid":[5,6,7],
     "Name":["Nouman","Anzaer","Kabes"],
    # "Salary":[2000,3000,4000],
})


# concatination the data

alldata = pd.concat([data1,data2],ignore_index=True,axis=1)
logger.debug(alldata)

# Merged Data 
# alldata = pd.merge(data1,data2,how="inner",on="Customid")
# alldata = pd.merge(data1,data2,how="outer",on="Customid")
# alldata = pd.merge(data1,data2,how="left",on="Customid")
# alldata = pd.merge(data1,data2,how="left",on="Customid")
# alldata = pd.merge(data1,data2,how="right",on="Customid")
# alldata = pd.merge(data1,data2,how="cross")
# logger.debug(alldata)