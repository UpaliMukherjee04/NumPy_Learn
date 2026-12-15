#5x5 matrix with random values and its mean
import numpy as np

np.random.seed(42)
arr = np.random.randint(1,101,size=(5,5))

print(arr)
print(arr.mean())