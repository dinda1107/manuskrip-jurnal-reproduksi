# fig1.py - Gambar 1: Jn (a) dan Yn (b), Sec 2.1
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv, yv
from config import *

def main():
    rho = np.linspace(0.01, 10, 500)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # (a) Jn, n=0-3 - regular
    for n in range(0, 4):
        axes[0].plot(rho, jv(n, rho), label=f"$J_{n}$")
    axes[0].set_title("(a) Regular $J_n$")
    axes[0].set_xlabel(r"$\rho$")
    axes[0].legend(); axes[0].grid(alpha=0.3)

    # (b) Yn, n=0-2 - singular, divergen di rho->0
    for n in range(0, 3):
        axes[1].plot(rho, yv(n, rho), label=f"$Y_{n}$")
    axes[1].set_ylim(-2, 1)
    axes[1].set_title("(b) Singular $Y_n$, divergen di $\\rho\\to 0$")
    axes[1].set_xlabel(r"$\rho$")
    axes[1].legend(); axes[1].grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("fig1_reproduksi.png", dpi=300)
    plt.savefig("fig1_reproduksi.pdf")
    print("Fig1 tersimpan. Jn regular, Yn dibuang di dalam inklusi (Sec 2.1)")

if __name__ == "__main__":
    main()
