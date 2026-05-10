import numpy as np #Basic linear algebra 
import numpy.linalg as ln #Matrix solvers/eigenvalues 
import scipy.optimize as opt #Optimization library 
import matplotlib.pyplot as plt #Plotting

xs = np.array([ 1.23,  0.12, -0.22]) 
ys = np.array([ 0.01,  0.98,  0.02]) 
zs = np.array([-0.11, -0.12,  1.76]) 
r  = np.array([ 1.22,  0.98,  1.52]) 

def f(p): return (xs - p[0])**2 + (ys - p[1])**2 + (zs - p[2])**2 - r**2
def J(p): return np.matrix([xs - p[0],
                            ys - p[1],
                            zs - p[2]]).T

p = 
while 
