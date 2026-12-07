# Plot 3 functions
# graph 1, graph 2 and their composition

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# variable
x = sp.Symbol('x', real=True)

# functions
f1 = x**2 - x + 2
f2 = sp.sqrt(x)

# compositions
f12 = f1.subs(x, f2) # f1(f2(x))
f21 = f2.subs(x, f1) # f2(f1(x))

# numerial
f1_num = sp.lambdify(x, f1, 'numpy')
f2_num = sp.lambdify(x, f2, 'numpy')
f12_num = sp.lambdify(x, f12, 'numpy')
f21_num = sp.lambdify(x, f21, 'numpy')

# domain
t = np.linspace(0.01, 2, 1000)

# plot
plt.figure(figsize=(10, 6))

plt.plot(t, f1_num(t), label = rf'$f_1(x) = {sp.latex(f1)}$', color='royalblue', linewidth=2.2)
plt.plot(t, f2_num(t), label = rf'$f_2(x) = {sp.latex(f2)}$', color='seagreen', linewidth=2.2)
plt.plot(t, f12_num(t), label = rf'$(f_1 \circ f_2)(x) = f_1(f_2(x)) = {sp.latex(f12)}$', color='crimson', linewidth=2.2)
plt.plot(t, f21_num(t), label = rf'$(f_2 \circ f_1)(x) = f_2(f_1(x)) = {sp.latex(f21)}$', color='darkorange', linewidth=2.2)

plt.xlabel(r'$x$', loc='right')
plt.ylabel(r'$y$', loc='top', rotation=0)
plt.title('Function Composition', fontsize=13, pad=14)
plt.grid(True, alpha=0.3)
plt.legend(loc='upper left', frameon=True)

plt.show()