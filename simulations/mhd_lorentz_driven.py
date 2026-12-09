"""
MHD Lorentz stub with applied drive — Resonant Vortex Reactor
Base physics (README): passive term is damping only.
Steady non-zero flow requires an external drive.

    m dv/dt = -(σ V B²) v - (C_d ρ A) v² + F_drive

F_drive options:
  A) Mechanical whip / unbalance proxy:  F_whip = const  [N]  (m=1 → m/s²)
  B) Applied current proxy:              F_J    = J_app * V * B  [N]
     (order-of-magnitude stand-in for ∫ (J_app × B) dV)

Run: python mhd_lorentz_driven.py
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# --- Toggle drive mode: "whip" | "J_app" | "none" ---
DRIVE_MODE = "whip"

def mhd_rhs(t, v, params, drive_mode):
    sigma, V, B, Cd, rho, A, F_whip, J_app = params
    v = v[0]
    damp = -(sigma * V * B**2) * v
    drag = -(Cd * rho * A) * v * abs(v)   # quadratic, sign-aware
    if drive_mode == "whip":
        F_drive = F_whip
    elif drive_mode == "J_app":
        F_drive = J_app * V * B           # simplified |J×B|·V proxy
    else:
        F_drive = 0.0
    return [damp + drag + F_drive]


# --- Parameters (tuned for visible 2–5 s ramp) ---
sigma = 3.4e6     # S/m   Galinstan
V = 5.0e-7        # m³    effective volume (sets tau ~ 0.9 s)
B = 0.8           # T
Cd = 0.8
rho = 6440        # kg/m³
A = 5.0e-5        # m²
F_whip = 0.15     # N     mechanical whip drive
J_app = 2.0e5     # A/m²  applied current proxy

params = [sigma, V, B, Cd, rho, A, F_whip, J_app]

# Analytic terminal velocity (whip mode, v>0): 0 = -k v - c v² + F  → solve quadratic
k = sigma * V * B**2
c = Cd * rho * A
if DRIVE_MODE == "whip" and F_whip > 0:
    # c v² + k v - F = 0
    v_term = (-k + np.sqrt(k**2 + 4 * c * F_whip)) / (2 * c)
elif DRIVE_MODE == "J_app" and J_app > 0:
    F = J_app * V * B
    v_term = (-k + np.sqrt(k**2 + 4 * c * F)) / (2 * c)
else:
    v_term = 0.0

sol = solve_ivp(
    mhd_rhs,
    [0, 5.0],          # was [0, 0.05]
    [0.0],
    args=(params, DRIVE_MODE),
    dense_output=True,
    rtol=1e-8,
    atol=1e-10,
)

t = np.linspace(0, 5.0, 800)
v = sol.sol(t)[0]

# in the plot:
plt.xlabel("Time (s)")   # not ms
# and if you had t * 1e3, use just t
)

t = np.linspace(0, 5.0, 800)
v = sol.sol(t)[0]

plt.figure(figsize=(9, 5))
plt.plot(t, v, color="#00B4D8", lw=2.2, label="v(t)")
if v_term > 0:
    plt.axhline(v_term, color="#E63946", ls="--", lw=1.5,
                label=f"v_terminal ≈ {v_term:.4f} m/s")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title(f"MHD damping + drag + applied drive ({DRIVE_MODE})")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("=== Driven MHD stub ===")
print(f"Drive mode: {DRIVE_MODE}")
print(f"k = σVB² = {k:.3e} 1/s")
print(f"Predicted v_terminal ≈ {v_term:.5f} m/s")
print(f"Sim final v = {v[-1]:.5f} m/s")
print("Damping still present; steady flow only because F_drive ≠ 0.")

print("=== Driven MHD stub ===")
print(f"Drive mode: {DRIVE_MODE}")
print(f"k = σVB² = {k:.3e} 1/s")
print(f"Predicted v_terminal ≈ {v_term:.5f} m/s")
print(f"Sim final v = {v[-1]:.5f} m/s")
print("Damping still present; steady flow only because F_drive ≠ 0.")