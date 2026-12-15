#From marks = np.array([45, 78, 32, 90, 67, 55]), print only the marks of 50 or above.
#Count how many students scored above the average.
#Replace every mark below 40 with 40 (a grace-marks rule), without using a loop.

import numpy as np
marks = np.array([45, 78, 32, 90, 67, 55])
print("Marks above 50:",marks[marks>=50])

count=0
avg=np.mean(marks)
print("Marks above average:",len(marks[marks>=avg]))

marks[marks<40]=40
print("Final grace marks updated:",marks)

