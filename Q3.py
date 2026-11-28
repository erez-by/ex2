import numpy as np
import matplotlib.pyplot as plt
import random

def Newton_Raphson(f, df, x0, tol=1e-7, max_iter=100):
    x = x0
    x_i = [x0]
    for i in range(max_iter):
        x_new = x - f(x) / df(x)
        x_i.append(x_new)
        if abs(x_new - x) < tol:
            break
        x = x_new
    return x_i


def main():
    f_x = lambda x : x**2 -25
    df_x = lambda x : 2*x
    x_0 = random.uniform(-10, 0)
    x_i = Newton_Raphson(f_x, df_x, x_0)
    root = x_i[-1]
    x_i = np.array(x_i)
    errors = np.abs(x_i - root)
    # Plotting the convergence of the Newton-Raphson method , add the root in the plot as a text box 
    plt.plot(errors, label='Error', color='blue')
    plt.yscale('log')
    plt.xlabel('Iteration')
    plt.ylabel('Error (log scale)')
    plt.title('Convergence of Newton-Raphson Method to root %f' % root)
    plt.legend()
    plt.savefig('Q3_negative_root.png')
    plt.show()

if __name__ == "__main__":
    main()