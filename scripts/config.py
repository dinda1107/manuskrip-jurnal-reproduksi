# config.py - Parameter persis Section 4.1 Manuskrip Revisi 3
import numpy as np

# --- Geometri & Material (Sec 4.1) ---
A_L = 1.0              # lattice constant aL, dinormalisasi = 1
EPS_C = 8.9            # epsilon rod, alumina-like
EPS_H = 1.0            # epsilon host, udara
R = 0.2 * A_L         # r = 0.2 aL
FILLING = np.pi * R**2 / A_L**2  # f ~ 0.126

# --- PWE (Eq. 11) ---
N_PWE = 10             # N=10 -> (2N+1)^2 = 441 plane waves
N_PWE_LIST = [2, 3, 5, 7, 10, 14]

# --- Multiple Scattering (Eq. 9-10) ---
N_MAX = 4              # |n| <= 4 -> matriks 9x9
N_ORDERS = list(range(-N_MAX, N_MAX+1))

# --- Ewald (Sec 4.1) ---
EWALD_ALPHA = 2.0 / A_L   # splitting parameter 2/aL
EWALD_N_RECIP = 11        # 11x11 vektor resiprokal
EWALD_N_DIRECT = 11       # 11x11 sel langsung

# --- Validasi Ewald (Sec 4.1) ---
K_VALID = 2.2 + 0.6j
KAPPA_VALID = np.array([0.7, 0.3])
L_VALID_MAX = 4

# --- Pencarian band (Sec 4.1) ---
FREQ_STEP = 0.004
ANOMALY_DISCARD_ABOVE = 0.03
ANOMALY_DISCARD_BELOW = 0.006

# --- Nilai referensi dari naskah ---
GAP_TM = (0.322, 0.443)
