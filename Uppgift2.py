import numpy as np #Basic linear algebra 
import numpy.linalg as ln #Matrix solvers/eigenvalues 
import scipy.optimize as opt #Optimization library 
import matplotlib.pyplot as plt #Plotting
import sys

x = np.array([1.000e-03, 1.584e-02, 2.511e-01, 3.981e+00, 6.309e+01, 1.000e+03])
y = np.array([3.155e-04, 1.787e-02, 3.475e-01, 9.596e+00, 5.388e+02, 7.147e+03]) 
(val, res, _, _) = ln.lstsq(np.matrix([[1 for i in x], np.log(x)]).T, np.asmatrix(np.log(y)).T)
print("least square residuals (log):", res)
a_lstsq = np.exp(val[0,0])
b_lstsq = val[1,0]
print(f"least squares: a, b = {a_lstsq}, {b_lstsq}")

val = opt.minimize(lambda v: ln.norm(v[0]*x**v[1] - y)**2, np.array([1,1]))
print(val)
val = val.x
a_min = val[0]
b_min = val[1]

val = opt.minimize(lambda v: ln.norm(v[0]*x**v[1]/y - 1)**2, np.array([1,1]))
print(val)
val = val.x
a_min_rel = val[0]
b_min_rel = val[1]

if __name__ == "__main__":
    save = len(sys.argv) > 1 and sys.argv[1] == "save"

    xs = np.linspace(x[0], x[-1])
    plt.plot(x, y, ".k",                  label="Data punkter")
    plt.plot(xs, a_lstsq*xs**b_lstsq,     label="least squares")
    plt.plot(xs, a_min*xs**b_min,         label="opt.minimize")
    plt.plot(xs, a_min_rel*xs**b_min_rel, label="opt.minimize relativ")
    plt.legend()
    if save:
        plt.savefig("Figures/Figure_2.png")
        plt.close()
    else:
        plt.show()
    
    plt.loglog(x, y, ".k",                  label="Data punkter i loglog")
    plt.loglog(xs, a_lstsq*xs**b_lstsq,     label="Least squares i loglog")
    plt.loglog(xs, a_min*xs**b_min,         label="opt.minimize i loglog")
    plt.loglog(xs, a_min_rel*xs**b_min_rel, label="opt.minimize relativ i loglog")
    plt.legend()
    if save:
        plt.savefig("Figures/Figure_3.png")
        plt.close()
    else:
        plt.show()
