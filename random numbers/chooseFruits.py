import numpy as np

rng = np.random.default_rng()
fruits=np.array(["apple","mango","banana","papaya","guava"])
print(rng.choice(fruits)) #also can set size 