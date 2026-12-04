"""Day 1: escape velocity calculator.

Escape velocity is the minimum launch speed needed to leave a body's
gravity for good (no engine running after launch, no air drag).
Formula: v_esc = sqrt(2 * G * M / r)
"""

import math

# Gravitational constant, CODATA 2018 value, units m^3 kg^-1 s^-2
G: float = 6.67430e-11

# name: (mass in kg, mean radius in m), from NASA planetary fact sheets
BODIES: dict[str, tuple[float, float]] = {
    "Moon": (7.346e22, 1.7374e6),
    "Mars": (6.4171e23, 3.3895e6),
    "Earth": (5.9722e24, 6.371e6),
    "Jupiter": (1.89813e27, 6.9911e7),
    "Sun": (1.9885e30, 6.957e8),
}


def escape_velocity(mass_kg: float, radius_m: float) -> float:
    """Return escape velocity in metres per second."""
    if mass_kg <= 0 or radius_m <= 0:
        raise ValueError("mass and radius must be positive")
    return math.sqrt(2 * G * mass_kg / radius_m)


def main() -> None:
    print(f"{'Body':<8} {'v_esc (km/s)':12}")
    print("-" * 21)
    for name, (mass, radius) in BODIES.items():
        v_km_s = escape_velocity(mass, radius) / 1000
        print(f"{name:<8} {v_km_s:>12.2f}")


if __name__ == "__main__":
    main()
