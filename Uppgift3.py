import numpy as np #Basic linear algebra 
import numpy.linalg as ln #Matrix solvers/eigenvalues 
import scipy.optimize as opt #Optimization library 
import matplotlib.pyplot as plt #Plotting

xs = np.array([ 1.23,  0.12, -0.22]) 
ys = np.array([ 0.01,  0.98,  0.02]) 
zs = np.array([-0.11, -0.12,  1.76]) 
r  = np.array([ 1.22,  0.98,  1.52]) 

def f(p): return (xs - p[0])**2 + (ys - p[1])**2 + (zs - p[2])**2 - r**2
def J(p): return -2*np.matrix([xs - p[0],
                               ys - p[1],
                               zs - p[2]]).T

def newton(p):
    iters = 1
    new = p - ln.solve(J(p), f(p))
    while ln.norm(new - p) > 1e-5:
        iters += 1
        p = new
        new = p - ln.solve(J(p), f(p))
    return (new, iters)

def print_newton(p):
    (res, iters) = newton(p)
    print(f"Newton with initial guess {[float(i) for i in p]} gave {res} in {iters} iterations")

print_newton(np.array([0, 0, 0]))
print_newton(np.array([1, 1, 1]))
print_newton(np.array([0.3407007110432360, 0.3907070706849901, 0.4758069306448354]))

print("Medelvärdet av de två lösningarna:")
print((newton(np.array([0,0,0]))[0] + newton(np.array([1,1,1]))[0])/2)
    
