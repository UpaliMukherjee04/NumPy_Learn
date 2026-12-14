import numpy as np

ages = np.array([[21,17,19,20,16,30,18,65],
                 [39,22,15,99,18,19,20,21]])

teens = ages[ages<20]
print("Teenagers:",teens)

#adults = ages[(ages>=18) & (ages<60)]

adults=np.where(ages>=18,ages,0) #elements that dont match the condition get the fill value 0 and preserves original shape of the array but slower than the  boolean indexing method
print("Adults:",adults)

seniors = ages[(ages>=60)]
print("Senior Citizens:",seniors)

