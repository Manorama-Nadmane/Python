# Measure of Central Tendency

# Mean

import numpy as np 

data = [1,2,3,4,5,6]

mean = np.mean(data)


print("Mean :",mean)

# Median

data = [1,2,3,4,5]

median = np.median(data)

print("Median :", median) 

# Mode

import scipy.stats as stats

data = [1,2,5,4,5]

mode = stats.mode(data)

print("Mode :", mode) 

