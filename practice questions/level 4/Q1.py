#Set a seed, then generate 10 random integers between 1 and 100. Run it twice and check that you get the same numbers.

import numpy as np

rng=np.random.default_rng(seed=1)

print(rng.integers(1,101,size=10))