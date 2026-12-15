#Given prices = np.array([120, 250, 80, 500]), add 18% GST to every price in one line.

import numpy as np
array=np.array([120,250, 80, 500])
print(array+0.18*array)