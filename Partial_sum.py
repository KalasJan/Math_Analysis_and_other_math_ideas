# Plot the partial sums of a trigonometric series:

# f(x) = sin(x) + 1/3 sin(x/3) + 1/5 sin(x/5) + ...

import math
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# ==========================================================

# I) Truncation (fixed number of terms N)

# 1) Define the domain
t = np.linspace(-12 * np.pi, 12 * np.pi, 2000)

# 2) Compute partial sums for different numbers of terms
terms_list = [31623]  # Number of odd terms to sum

plt.figure(figsize=(10, 6))
plt.axhline(0, color='black', linewidth=0.8)

for n_terms in terms_list:
    f_t = np.zeros_like(t)
    # Generate first n_terms odd numbers: 1, 3, 5, ..., 2*n_terms - 1
    odd_numbers = np.arange(1, 2 * n_terms, 2)
    
    for k in odd_numbers:
        f_t += (1 / k) * np.sin(t / k)
        
    plt.plot(t, f_t, label=f'N = {n_terms} terms')

# 3) Formatting and labels
plt.grid(True, alpha=0.3)
plt.legend()
plt.title(r'Partial sums of $f(x) = \sum_{n=0}^{N-1} \frac{1}{2n+1} \sin\left(\frac{x}{2n+1}\right)$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.tight_layout()
plt.show()

# =============================================

# II) Stopping by tolerance / epsilon (for a single point x)

x = 10
total = 0.0
k1 = 1
k2 = k1
tolerance = 1e-8

while True:
    term = (1 / k2) * math.sin(x / k2)
    total += term
    
    # Stop when the term is smaller than tolerance (k2 > abs(x) avoids accidental sin(x/k2) == 0 zeros)
    if k2 > abs(x) and abs(term) < tolerance:
        break
        
    k2 += 2  # Next odd number

print(f"Result for x = {x}, k1 = {k1}: {total:.8f} (stopped at k2 = {k2})")

# =================================================

# III) Analytical / symbolic summation (SymPy) - different example, Basel problem

n = sp.Symbol('n', integer=True, positive=True)

inf_sum = sp.summation(1 / n**2, (n, 1, sp.oo))

print(inf_sum)