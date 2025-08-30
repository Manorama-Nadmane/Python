# Measure of Variability

import statistics as sts

# Mean

import numpy as np 

data = [1,2,3,4,5,6]

mean = np.mean(data)

print("Mean :",mean)

# Range

data = [1,2,3,4,5]

maxv = max(data)
minv = min(data)

range = maxv - minv 
print("Range :",range)

# Variance 

data = [1,2,3,4,5]
variance = 0
for i in data:
    variance = variance +(i- mean)**2
answer = variance/(len-1)
print("Answer :",answer)
print("-----------------------")

print("Variance :",sts.variance(data))



# Standard Deviation

# 
