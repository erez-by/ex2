import numpy as np
import matplotlib.pyplot as plt
Eps = 1e-8

def Bisection(func, a,b ,delta , max_iter):

    if func(a)*func(b) >= 0:
        raise ValueError("The function must have different signs at the endpoints a and b.")

    iteration =0 
    func_iter = [func(a), func(b)]
    while (b - a) / 2 > delta and iteration < max_iter:
        c = (a + b) / 2
        if func(a)*func(c) < 0:
            b = c
        else:
            a = c
        iteration += 1
        func_iter.append(func(c))
    return (a + b) / 2, func_iter , iteration


def Regular_Falsi(func, a, b, delta, max_iter):
    if func(a)*func(b) >= 0:
            raise ValueError("The function must have different signs at the endpoints a and b.")
    
    iteration =0 
    func_iter = [func(a), func(b)]
    c_prev = None
    while iteration < max_iter:
        c = b - (func(b)*(b-a)/(func(b)-func(a)))
        iteration += 1
        func_iter.append(func(c))
        if func(c) == 0 or (c_prev is not None and abs(c - c_prev) < delta):
            break
        if func(a)*func(c) < 0:
            b = c
        else:
            a = c
        c_prev = c
    return c , func_iter , iteration


def plot_iterations(results):
    fig, ax = plt.subplots(figsize=(10, 5))

    summary = ["Iterations until convergence:"]
    for name, color, func_iter, iterations in results:
        values = func_iter[2:]
        ax.plot(range(1, len(values) + 1), values, color=color, linewidth=2,
                marker="o", markersize=5, label=name)
        summary.append(f"{name}: {iterations}")

    ax.axhline(0, color="gray", linewidth=1, linestyle="--")
    ax.set_xlabel("Iteration number")
    ax.set_ylabel("f(c)")
    ax.set_title("Bisection vs. Regula Falsi")
    ax.xaxis.get_major_locator().set_params(integer=True)
    ax.grid(alpha=0.3)
    ax.legend()

    # text box to the right of the graph
    ax.text(1.03, 0.5, "\n".join(summary), transform=ax.transAxes, va="center",
            bbox=dict(boxstyle="round", facecolor="white", edgecolor="gray"))

    fig.tight_layout()
    plt.savefig("bisection_vs_regula_falsi.png", dpi=300)
    plt.show()
    


def main():
    func = lambda x :(4-x**2)**0.5-(6-x**2)**0.5/2
    a=0
    b=2
    delta = 1e-6
    max_iter = 100

    root_bisection, func_iter_bisection, iter_bisection = Bisection(func, a, b, delta, max_iter)
    root_falsi, func_iter_falsi, iter_falsi = Regular_Falsi(func, a, b, delta, max_iter)

    print(f"Bisection Method: Root = {root_bisection}, Iterations = {iter_bisection}")
    print(f"Regula Falsi Method: Root = {root_falsi}, Iterations = {iter_falsi}")

    plot_iterations([
        ("Bisection", "#2a78d6", func_iter_bisection, iter_bisection),
        ("Regula Falsi", "#eb6834", func_iter_falsi, iter_falsi),
    ])
    


if __name__ == "__main__":
    main()
