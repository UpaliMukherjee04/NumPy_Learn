#Make an array of the even numbers from 2 to 20. Print its shape, dtype and size.
import numpy as np

array = np.array([2,4,6,8,10,12,14,16,18,20])
print("Dimension of array:",array.ndim)
print("Datatype of array",type(array))
print("Rows and columns(shape):",array.shape)
print("Size:",array.size)