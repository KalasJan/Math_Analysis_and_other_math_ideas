# plot the function f(x), derivative and integral

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x = sp.Symbol('x')

# functions
y = x * sp.sin(x) + sp.log(x, 2)
y_num = sp.lambdify(x, y, 'numpy')

dx = sp.diff(y, x)
dx_num = sp.lambdify(x, dx, 'numpy')

integral = sp.integrate(y, x)
integral_num = sp.lambdify(x, integral, 'numpy')

# titles
y_latex = sp.latex(y)
dx_latex = sp.latex(dx)
integral_latex = sp.latex(integral)

# graphs
t = np.linspace(0.01, 2 * np.pi, 500)

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(7, 8), sharex=True)

# 1) f(x)
ax1.plot(t, y_num(t), color='red')

ax1.set_ylabel('y')
ax1.set_title(rf'$f(x) = {y_latex}$')
#ax1.set_aspect('equal', adjustable='box')
ax1.grid(True)

# 2) 1st derivative
ax2.plot(t, dx_num(t), color='saddlebrown')
ax2.set_ylabel('y')
ax2.set_title(rf"$f'(x) = {dx_latex}$")
ax2.grid(True)

# 3) integral
ax3.plot(t, integral_num(t), color='Purple')
ax3.set_ylabel('y')
ax3.set_title(rf'$\int f(x)\,dx = {integral_latex}\quad(+C)$')
ax3.grid(True)

plt.tight_layout()
plt.show()