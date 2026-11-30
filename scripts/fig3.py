# fig3.py - Error of asymptotic approximation
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv

x = np.linspace(1, 20, 500)
exact = jv(0, x)
asympt = np.sqrt(2/(np.pi*x)) * np.cos(x - np.pi/4)
err = np.abs(exact - asympt)

plt.figure(figsize=(8, 5))
plt.semilogy(x, err, label='|Exact - Asymptotic|')
plt.xlabel('x')
plt.ylabel('Absolute error (log scale)')
plt.title('Error of Asymptotic Approximation for $J_0(x)$')
plt.legend()
plt.grid(alpha=0.3, which='both')
plt.tight_layout()
plt.savefig('../figures/fig3_error.png', dpi=300)
plt.show()
