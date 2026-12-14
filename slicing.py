import numpy as np
array=np.array([[1,2,3,4],
                [5,6,7,8],
                [9,10,11,12],
                [13,14,15,16]])

#array[start:end:step]
print(array[1:3])  #list at index 1 and 2
print(array[0])  #list at index 0
print(array[-1])   #last row
print(array[::-1]) #reverse the order of rows

#column selection: array[row,column]
print(array[0,0])   
print(array[:,0])   #first column-select all rows and their nth column
print(array[:,-2]) #2nd column from the back
print(array[:,0:3]) #first 3 columns
print(array[:,1::2]) #2nd column to the last column with step value 2 so 2nd and 4th column

print(array[0:2,0:2]) #1st two columns of 1st two rows

