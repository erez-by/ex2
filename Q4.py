import numpy as np
import matplotlib.pyplot as plt
from typing import Callable 

def Multi_Dim_Newton_Raphson(F: Callable[[np.ndarray], np.ndarray], J: Callable[[np.ndarray], np.ndarray], x0: np.ndarray, tol=1e-7, max_iter=100) -> np.ndarray:
    x = x0
    x_i = [x0]
    for i in range(max_iter):
        delta_x = np.linalg.solve(J(x), F(x))
        x_new = x - delta_x
        x_i.append(x_new)
        if np.linalg.norm(delta_x) < tol:
            break
        x = x_new
    return np.array(x_i)


def F(x: np.ndarray) -> np.ndarray:
    x1, x2, x3 = x
    return np.array([
        3*x1 - np.cos(x2*x3) - 0.5,
        x1**2 - 81*(x2 + 0.1)**2 + np.sin(x3) + 1.06,
        np.exp(-x1*x2) + 20*x3 + (10*np.pi - 3)/3,
    ])


def J(x: np.ndarray) -> np.ndarray:
    x1, x2, x3 = x
    return np.array([
        [3,                   x3*np.sin(x2*x3),    x2*np.sin(x2*x3)],
        [2*x1,                -162*(x2 + 0.1),     np.cos(x3)],
        [-x2*np.exp(-x1*x2),  -x1*np.exp(-x1*x2),  20],
    ])

def main():
    x0 = np.array([0.1, 0.1, -0.1])
    x_i = Multi_Dim_Newton_Raphson(F, J, x0)
    root = x_i[-1]
    errors = np.linalg.norm(x_i - root, axis=1)
    
    # Plotting the convergence of the Multi-Dimensional Newton-Raphson method
    plt.plot(errors, label='Error', color='blue')
    plt.yscale('log')
    plt.xlabel('Iteration')
    plt.ylabel('Error (log scale)')
    plt.title('Convergence of Multi-Dimensional Newton-Raphson Method ')
    plt.legend()
    plt.savefig('Q4_multidim_root.png')
    plt.show()
    print(f"Root found: {root}")

if __name__ == "__main__":
    main()