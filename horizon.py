"""Horizon and signal-spotting distance.

How far can you see from a given height before Earth's curve hides things?
    horizon distance d = sqrt(h * (2R + h))
where R is Earth's radius and h is your eye height (both in metres).
Two objects can see each other if the gap is under horizon(h1) + horizon(h2).
(Ignores atmospheric refraction, which in practice adds about 8% extra range.)
"""

import math

EARTH_RADIUS_M: float = 6_371_000  # mean radius, NASA Earth fact sheet


def horizon_km(height_m: float) -> float:
    """Return distance to the horizon in km for an eye height in metres."""
    if height_m < 0:
        raise ValueError("height cannot be negative")
    return math.sqrt(height_m * (2 * EARTH_RADIUS_M + height_m)) / 1000


def read_height(prompt: str) -> float:
    """Keep asking until the user types a valid, non-negative number."""
    while True:
        text = input(prompt)
        try:
            height = float(text)
            horizon_km(height)  # reuses the negative
            return height
        except ValueError as error:
            print(f"Invalid input ({error}). Try again.")


def main() -> None:
    you = read_height("Your eye height (m): ")
    target = read_height("Height of the thing you want to spot (m): ")

    d_you = horizon_km(you)
    d_target = horizon_km(target)
    print(f"\nYour horizon: {d_you:.1f} km")
    print(f"\nTarget horizon: {d_target:.1f} km")
    print(f"Max sighting distance: {d_you + d_target:.1f} km")


if __name__ == "__main__":
    main()
