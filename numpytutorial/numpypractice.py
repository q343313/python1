

import numpy as np 
from loguru import logger
import random
from array import array
import statistics

tempreture = [34,24,64,54,34,65,34,64,64]
newlist = np.array(tempreture)

logger.debug(newlist[2:6])
logger.debug(newlist[4])
logger.debug(newlist[4:8:2])
logger.debug(newlist[::-1])

# logger.debug(newlist[2 > 40:7 <70])

# newlist.sort()
# logger.debug(newlist)
# logger.debug(newlist.mean())
# logger.debug(newlist.max())
# logger.debug(newlist.min())
# logger.debug(newlist.sum())
# logger.debug(newlist.std())
# logger.debug(newlist.var())
# logger.debug(newlist.conjugate())

# logger.debug(newlist + 5)
# logger.debug(newlist * 5)
# logger.debug(newlist / 2)
# logger.debug(tempreture + 4)

# newlist[2] = 100
# logger.debug(newlist)

# logger.debug(newlist.astype(float))
# logger.debug(newlist.astype(str))
# logger.debug(newlist.astype(int))

# chanist = [float(val) for val in tempreture]
# logger.debug(chanist)

# logger.debug(newlist)
# logger.debug(newlist.shape)
# logger.debug(newlist.size)
# logger.debug(type(newlist))
# logger.debug(newlist.astype(int))

# dimin = np.full((2,3),[[2,3,4],[4,5,6]])
# dini1 = np.array([1,2,3,4])
# dini2 = np.array([[1,2,3,4],[2,3,4,5]])
# dini3 = np.array([[[1,2,3,4],[1,2,3,4],[1,2,3,4]]])
# logger.debug(dini1.ndim)
# logger.debug(dini2.ndim)
# logger.debug(dini3.ndim)

# logger.debug(newlist.dtype)

# logger.debug(dimin.diagonal())


# identity_matrix = np.eye(4)
# logger.debug(identity_matrix)

# neware = np.arange(1,10,2)
# logger.debug(neware)

# neware = np.full(3,[6,5,4])
# neware = np.full(3,4)
# neware = np.full((3,4),[[1,2,4,4],[4,3,2,1],[5,6,7,8]])
# logger.debug(neware)

# onelist = np.ones(5)
# onelist = np.ones((2,3))
# logger.debug(onelist)

# zeroslist = np.zeros((5,3))
# logger.debug(zeroslist)

# print(newlist.mean())
# logger.debug(newlist.sum())
# diminsion1 = np.array([1,2,3,4,5])
# diminsion2 = np.array([[1,2,3,4,5],[1,2,3,4,5],[2,3,4,5,5]])
# diminsion3 = np.array([[1,2,3,4,5],[1,2,3,4,4]])
# logger.debug(diminsion1)
# logger.debug(diminsion2)
# logger.debug(diminsion3)

# logger.debug(array("i",[1,2,3,5]))


# tem = 0
# for val in tempreture:
#     tem += val 

# citytem = tem/len(tempreture)
# logger.debug(citytem)



# millionlist = [random.randint(1,100000) for val in range(10000)]
# logger.debug(millionlist)

# newtem = 0
# for vl in millionlist:
#     newtem += vl 

# ave = newtem/len(millionlist)
# logger.debug(ave)