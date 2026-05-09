import numpy as np #Basic linear algebra 
import numpy.linalg as ln #Matrix solvers/eigenvalues 
import scipy.optimize as opt #Optimization library 
import matplotlib.pyplot as plt #Plotting

data = {
    0    :  130, #hur många värdesiffror
    4    :  126,
    5    :  125,
    7    :  123,
    12   :  120,
    14   :  119,
    16   :  118,
    20   :  116,
    24   :  115,
    28   :  114,
    31   :  113,
    34   :  112,
    37.5 :  111,
    41   :  110}

t = np.array([4,5,7,12,14,16,20,24,28,31,34,37.5,41]) 
T = np.array([126,125,124,120,119,118,116,115,114,113,112,111,110]) 
plt.plot(t,T,"k.",label = "data points") 
# Add/Calculate/Plot Approximations here 
plt.legend() 
plt.show()
