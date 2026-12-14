import numpy as np

array=np.array([1,2,3,4.05,6.99])

print("Square root of each element:",np.sqrt(array)) #sq root of each number in the array
print("Rounded values:",np.round(array))  #floor() & ceil() also available
print(np.pi) #return pi value


#example question
radii=np.array([1,2,3])
print("Area of each circle with twice the radii:",np.pi*radii*2**2)

