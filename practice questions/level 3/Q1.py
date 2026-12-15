#Make a 3×4 array of marks. Find the overall mean, the mean of each row, and the highest value in each column.
#Find the position of the largest value (hint: argmax).
#Find the standard deviation of the marks.

import numpy as np

marks = np.array([[78, 85, 62, 90],
                  [45, 38, 71, 55],
                  [92, 88, 79, 67]])

print("Overall mean:",np.mean(marks))
print("Row wise mean:",np.mean(marks,axis=1))
print("Position of largest value:",np.argmax(marks))
print("Standarc Deviation:",np.std(marks))