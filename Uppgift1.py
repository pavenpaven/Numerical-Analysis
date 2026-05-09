import numpy as np #Basic linear algebra 
import numpy.linalg as ln #Matrix solvers/eigenvalues 
import scipy.optimize as opt #Optimization library 
import matplotlib.pyplot as plt #Plotting

t = np.array([4,  5,  7,  12, 14, 16, 20, 24, 28, 31, 34, 37.5,41]) 
T = np.array([126,125,124,120,119,118,116,115,114,113,112,111,110]) 

T0    = 130
T_omg = 60
(beta_mat, _, _, _) = ln.lstsq(np.asmatrix(t).T, np.asmatrix(np.log(T0 - T_omg) - np.log(T - T_omg)).T)
beta = beta_mat[0,0]


if __name__ == "__main__":
    print(f"beta: {beta}")
    plt.plot(t,T,"k.",label = "Data punkter") 
    # Add/Calculate/Plot Approximations here 
    ts = np.linspace(0, 41)
    plt.plot(ts, T_omg + (T0 - T_omg)*np.exp(- beta * ts), label = "Newtons avsvalningslag med optimalt beta")
    plt.ylabel("Temperatur i Farenheit")
    plt.xlabel("Minuter efter uppvärmning")
    plt.legend()
    plt.show()
