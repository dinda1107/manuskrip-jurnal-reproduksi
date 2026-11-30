# fig1.py - Plot Bessel functions Jn and Yn
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv, yv

x = np.linspace(0.1, 20, 500)

plt.figure(figsize=(8, 5))
for n in [0, 1, 2]:
    plt.plot(x, jv(n, x), label=f'$J_{n}(x)$')
    plt.plot(x, yv(n, x), '--', label=f'$Y_{n}(x)$')

plt.axhline(0, color='k', linewidth=0.8)
plt.xlabel('x')
plt.ylabel('Amplitude')
plt.title('Bessel Functions of First and Second Kind')
plt.legend(ncol=3, fontsize=9)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../figures/fig1_bessel.png', dpi=300)
plt.show()
