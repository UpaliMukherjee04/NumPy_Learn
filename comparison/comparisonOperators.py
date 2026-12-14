import numpy as np

scores = np.array([91,55,100,73,82,64])

print(scores == 100) #check if any score is 100 and return boolean array
print(scores>=70)

scores[scores<60]=0 #elements less than 60 get displayed as 0
print(scores)