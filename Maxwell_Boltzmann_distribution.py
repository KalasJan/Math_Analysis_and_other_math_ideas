# Plot the Maxwell - Boltzmann distribution
# Probability density function (PDF)
# Cumulative distribution function (CDF)
# x > 0, a > 0

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

a_val = [1/2, 1, 2]

# variable
x, a = sp.symbols('x a', positive=True)

# function
pdf_sp = sp.sqrt(2/sp.pi) * ((x**2) / (a**3)) * sp.exp((-x**2) / (2*a**2))
cdf_sp = sp.simplify(sp.integrate(pdf_sp, (x, 0, x)))

# numerical function
pdf_num = sp.lambdify((x, a), pdf_sp, 'numpy')
cdf_num = sp.lambdify((x, a), cdf_sp, ['scipy', 'numpy'])

# domain, x > 0
x_dom = np.linspace(0.01, 20, 5000)

# plot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5), sharex=True)
colors = ['crimson', 'royalblue', 'seagreen']

for val, col in zip(a_val, colors):
    a_lbl = sp.nsimplify(val)  # displays fractions cleanly in LaTeX
    ax1.plot(x_dom, pdf_num(x_dom, val), color=col, linewidth=2.2, label=rf'$a = {sp.latex(a_lbl)}$')
    ax2.plot(x_dom, cdf_num(x_dom, val), color=col, linewidth=2.2, label=rf'$a = {sp.latex(a_lbl)}$')
    
# PDF graph
ax1.set_ylabel(r'$f(x; a)$', loc='top', rotation=0)
ax1.set_title('Probability Density Function (PDF)')
ax1.set_ylim(0, 1.25)
ax1.legend()

# CDF graph
ax2.set_xlabel(r'$x$', loc='right')
ax2.set_ylabel(r'$F(x; a)$', loc='top', rotation=0)
ax2.set_title(rf'Cumulative Distribution Function (CDF)')
ax2.legend()
ax2.set_xlim(0, 8)
ax2.set_ylim(0, 1.08)

# title and show
plt.suptitle('Maxwell–Boltzmann Distribution')
plt.tight_layout()
plt.show()