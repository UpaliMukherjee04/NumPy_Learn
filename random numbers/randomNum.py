import numpy as np

rng = np.random.default_rng(seed=1)  #seed reprodices same results

print(rng.integers(1,7))  #2nd number is exclusive-prints numbers between 1 ato 6
print(rng.integers(1,101,size=3)) #3 numbers randomly
print(rng.integers(1,101,size=(3,2))) #3 rows 2 columns 

print(np.random.uniform(low=-1,high=1,size=3))  #floating number between 0 and 1 without range

