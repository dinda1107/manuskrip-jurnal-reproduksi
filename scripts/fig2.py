# fig2.py - Asymptotic vs exact Bessel J0
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv

x = np.linspace(1, 20, 500)
exact = jv(0, x)
asympt = np.sqrt(2/(np.pi*x)) * np.cos(x - np.pi/4)

plt.figure(figsize=(8, 5))
plt.plot(x, exact, label=r'Exact $J_0(x)$')
plt.plot(x, asympt, '--', label=r'Asymptotic $J_0(x)$')
plt.axhline(0, color='k', linewidth=0.8)
plt.xlabel('x')
plt.ylabel('Amplitude')
plt.title('Exact vs Asymptotic Bessel $J_0$')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../figures/fig2_asymptotic.png', dpi=300)
plt.show()
