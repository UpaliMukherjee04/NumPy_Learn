import numpy as np

array = np.array([[1,2,3,4,5],[6,7,8,9,10]])

print(np.sum(array))
print(np.mean(array))
print(np.std(array))  #std deviation of the data 
print(np.min(array)) #or max() for max element
print(np.argmin(array)) #position of min value (index)-- argmax() also available

print(np.sum(array, axis=0))  #sum of columns
print(np.sum(array, axis= 1)) #sum of rows
