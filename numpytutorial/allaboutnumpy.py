

import numpy as np
from loguru import logger
import random
from faker import Faker



pylist = [20,40,50,30,30,61,70,90]
logger.debug(pylist)

nplist = np.array(pylist)
logger.debug(nplist)

newarry = np.array([[5,4,3,2,1],[44,33,22,11,55],[9,8,7,6,5]])

# logger.debug(newarry[newarry > 5])
# logger.debug(newarry[0][newarry[0] > 3])

# logger.debug(nplist[nplist > 50])
# mask = nplist % 2 != 0
# logger.debug(nplist[mask])

# logger.debug(newarry)
# logger.debug(newarry[2])
# logger.debug(newarry[1,2:4])
# logger.debug(np.sort(newarry))
# logger.debug(np.sort(newarry,axis=1))
# logger.debug(np.sort(newarry,axis=0))

# newlis  = nplist.reshape(4,2)
# logger.debug(newlis)

# logger.debug(newlis.flatten())
# logger.debug(newlis.ravel())




# logger.debug(nplist.sort())

# logger.debug(np.array([1,2,4,5]))
# logger.debug(np.arange(0,10,2))
# logger.debug(np.zeros((2,3)))
# logger.debug(np.ones(4))
# logger.debug(np.eye(4))
# logger.debug(np.full((3,4),6))


# logger.debug(nplist[::-1])
# logger.debug(nplist + 5)
# logger.debug(nplist * 2)

# logger.debug(nplist[0])
# logger.debug(nplist[0:4])
# logger.debug(nplist[:])
# logger.debug(nplist[:6])
# logger.debug(nplist[3:])
# logger.debug(nplist[3:-2])
# logger.debug(nplist[1:5])

# logger.debug(nplist.astype(float))
# logger.debug(nplist.astype(str))

# logger.debug(nplist.size)
# logger.debug(nplist.shape)
# logger.debug(nplist.dtype)
# logger.debug(nplist.ndim)

# logger.debug(nplist.sum())
# logger.debug(nplist.mean())
# logger.debug(nplist.min())
# logger.debug(nplist.max())
# logger.debug(nplist.std())

# dim1list = np.array([1,2,3,5])
# dim2list = np.array([[1,2,3,4],[5,6,7,8]])
# dim3list = np.array([[[1,2,3,4,5],[6,7,8,8,9]],[[1,2,3,4,56],[5,3,2,2,1]]])
# logger.debug(dim1list)
# logger.debug(dim2list)
# logger.debug(dim3list)

# logger.debug(dim1list.ndim)
# logger.debug(dim2list.ndim)
# logger.debug(dim3list.ndim)