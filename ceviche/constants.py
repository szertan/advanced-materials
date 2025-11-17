from numpy import sqrt

"""
Physical constants for electromagnetic simulations.
All values in SI units.
"""

# Vacuum permittivity (electric constant) - how easily electric fields form in vacuum
EPSILON_0 = 8.85418782e-12  # [F/m] or [C²/(N·m²)]

# Vacuum permeability (magnetic constant) - how easily magnetic fields form in vacuum  
MU_0 = 1.25663706e-6  # [H/m] or [N/A²]

# Speed of light in vacuum - fundamental speed limit
C_0 = 1 / sqrt(EPSILON_0 * MU_0)  # [m/s] ≈ 3×10⁸ m/s

# Vacuum impedance - relates E and H field magnitudes in free space
ETA_0 = sqrt(MU_0 / EPSILON_0)  # [Ω] ≈ 377 Ω

# Elementary charge - magnitude of electron/proton charge
Q_e = 1.602176634e-19  # [C]