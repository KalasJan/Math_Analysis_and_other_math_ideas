# Podobnost matic pres Jordanuv rozklad

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Příklad matice
A_sp = sp.Matrix([
    [1,  2,  3,  -4],
    [5,  -6,  7,  -8],
    [-9, 10, -11, 12],
    [13, -14, 15, -16]
])

# Vypocet i vypis vsech Vlastnich cisel a jejich nasobnost
eigenvals = A_sp.eigenvals()

print("Vlastní čísla matice A:")
for val, mult in eigenvals.items():
    print(f"  λ = {val}  (≈ {complex(val.evalf()):.2g})  | násobnost: {mult}")

# Výpočet matice přechodu P a Jordanovy normální formy J (platí: A = P * J * P^-1)
P_sp, J_sp = A_sp.jordan_form()

# Prevod na NumPy pole v komplexnich cislech pro vykreslení
A_np = np.array(A_sp, dtype=complex)
P_np = np.array(P_sp, dtype=complex)
J_np = np.array(J_sp, dtype=complex)

# test nenulove Im(λ)
has_imag = any(np.any(np.abs(m.imag) > 1e-10) for m in (A_np, P_np, J_np))

# Sestaveni radku pro vykresleni (1 radek pro realne, 2 radky pro komplexni)
rows = [('Re', [A_np.real, P_np.real, J_np.real])]
if has_imag:
    rows.append(('Im', [A_np.imag, P_np.imag, J_np.imag]))

titles = ['Původní matice A', 'Matice přechodu P', 'Jordanova forma J']

# Vykresleni
fig, axes = plt.subplots(len(rows), 3, figsize=(13, 4.8 * len(rows)), squeeze=False)

for row_idx, (part_label, mats) in enumerate(rows):
    for col_idx, (mat, base_title) in enumerate(zip(mats, titles)):
        ax = axes[row_idx, col_idx]
        limit = np.max(np.abs(mat)) or 1.0  # Pojistka proti čistě nulové matici
        
        im = ax.matshow(mat, cmap='coolwarm', vmin=-limit, vmax=limit)
        ax.set_title(f'{part_label}({base_title})', pad=15)
        fig.colorbar(im, ax=ax, shrink=0.65)
        
        for (i, j), val in np.ndenumerate(mat):
            clean_val = 0.0 if abs(val) < 1e-10 else val
            ax.text(j, i, f'{clean_val:.2f}', ha='center', va='center',
                    color='black', fontweight='bold')

fig.suptitle(r'Podobnost matic: $A = P \cdot J \cdot P^{-1}$', fontsize=14, y=0.98)
plt.tight_layout()
plt.show()