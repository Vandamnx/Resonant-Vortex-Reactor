"""
MHD Lorentz damping stub — Resonant Vortex Reactor
Matches README Physics (Fact): magnetic term is damping, not net drive.

Governing equation (m = 1 for normalized mass):
    dv/dt = -(σ V B²) v - (C_d ρ A) v²

- First term: standard MHD drag on a conducting volume in B (Lenz).
- Second term: quadratic fluid drag.
- No applied J → no net EM drive. Terminal state is rest unless an
  external drive (mechanical whip or applied current) is added.

Run: python mhd_lorentz_stub.py
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt


def lorentz_mhd(t, v, params):
    sigma, V, B, Cd, rho, A = params
    # Damping form (dimensionally consistent force / mass)
    dvdt = -(sigma * V * B**2) * v - (Cd * rho * A) * v**2
    return [dvdt]


# --- Parameters (Galinstan-oriented starting point) ---
sigma = 3.4e6   # S/m  Galinstan conductivity
V = 0.05        # m³   effective conducting volume (tune to geometry)
B = 0.8         # T    characteristic field
Cd = 0.8        # -    drag coefficient
rho = 6440      # kg/m³ Galinstan density
A = 0.0005      # m²   cross-section for quadratic drag

params = [sigma, V, B, Cd, rho, A]

sol = solve_ivp(
    lorentz_mhd,
    [0, 5],
    [0.5],              # initial velocity m/s
    args=(params,),
    dense_output=True,
    rtol=1e-6,
    atol=1e-9,
)

t = np.linspace(0, 5, 600)
v = sol.sol(t)[0]

plt.figure(figsize=(9, 5))
plt.plot(t, v, linewidth=2.2, color="#00B4D8", label="Flow velocity")
plt.axhline(0, color="#666", linewidth=1, alpha=0.5)
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title("MHD damping + quadratic drag\n(no applied J → velocity decays)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("=== MHD damping stub ===")
print(f"Initial v: {v[0]:.4f} m/s")
print(f"Final v:   {v[-1]:.6f} m/s")
print("Expected: decay toward 0 (damping only, no external drive).")
print("To get steady non-zero flow, add an applied drive term (e.g. J_app × B or mechanical whip).")