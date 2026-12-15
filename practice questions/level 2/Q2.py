#Find the distance between the points (1,2) and (4,6) using NumPy only.

import numpy as np
arr1=np.array([1,2])
arr2=np.array([4,6])
arr3=(arr2-arr1)**2

dist=np.sum(arr3)**0.5
print("distance:",dist)