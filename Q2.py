import matplotlib.pyplot as plt
import numpy as np

g_x = lambda x: 1/8 *x*(3-((x**2)/4))+3/8*x*(1+(4/x**2))
g_tag_x = lambda x: 1/8 * (3-((x**2)/4)) + 1/8 * x * (-2*x/4) + 3/8 * (1+(4/x**2)) + 3/8 * x * (-8/x**3)

x = np.linspace(0.5, 4, 100)
plt.plot(x,np.abs(g_tag_x(x)), label="|g'(x)|", color='blue')
plt.axhline(1, color='red', linestyle='--', label='y=1')
plt.legend()
plt.xlabel('x')
plt.ylabel('|g\'(x)|')
plt.savefig('g_tag_x_plot.png')
plt.show()
#print the values of g(x) at x=0.949 and x=4.21
print("g(x) at x=0.949 and x=2.2656527212460156:")
print( g_x(0.949) ,g_x(2.2656527212460156) )


plt.plot(x,g_x(x), label="g(x)", color='green')
#plot a square at x=0.949 and x=2.2656527212460156 
plt.axhline(y=g_x(0.949), color='red', linestyle='--', label='g(0.949)')
plt.axhline(y=g_x(2.2656527212460156), color='blue', linestyle='--', label='g(2.2656527212460156)')
plt.axvline(x=0.949, color='red', linestyle='--')
plt.axvline(x=2.2656527212460156, color='blue', linestyle='--')
plt.legend()
plt.savefig('g_x_plot.png')
plt.show()

