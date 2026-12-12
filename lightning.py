"""Day 3: lightning distance CLI.

Count the seconds between the flash and the thunder.
Light arrives almost instantly; sound travels about 343 m/s at 20 C.
    distance (m) = speed of sound (m/s) * seconds
"""

import argparse

# Speed of sound in dry air, approx: v = 331.3 + 0.606 * T (T in Celsius)
SOUND_AT_0C_M_S: float = 331.3
SOUND_PER_DEGREE: float = 0.606

# Flash-to-bang under 30 s (about 10 km) is the classic "30-30 rule" danger zone
DANGER_SECONDS: float = 30.0


def speed_of_sound(temp_c: float) -> float:
    """Return the approximate speed of sound in air, in m/s."""
    return SOUND_AT_0C_M_S + SOUND_PER_DEGREE * temp_c


def strike_distance_km(seconds: float, temp_c: float = 20.0) -> float:
    """Return distance to a lightning strike in km from flash-to-bang seconds."""
    if seconds < 0:
        raise ValueError("seconds cannot be negative")
    return speed_of_sound(temp_c) * seconds / 1000


def safety_message(seconds: float) -> str:
    """Return advice based on flash-to-bang time."""
    if seconds < DANGER_SECONDS:
        return "DANGER: strike is close. Get inside a building or hard-top car now."
    return (
        "WARNING: if you can hear thunder, you are within striking range. Head inside."
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate distance to a lightning strike."
    )
    parser.add_argument("seconds", type=float, help="seconds between flash and thunder")
    parser.add_argument(
        "--temp",
        type=float,
        default=20.0,
        help="air temperature in Celsius (default: 20)",
    )
    args = parser.parse_args()

    km = strike_distance_km(args.seconds, args.temp)
    print(f"Speed of sound at {args.temp:.0f} C: {speed_of_sound(args.temp):.1f} m/s")
    print(f"Strike distance: {km:.2f} km")
    print(safety_message(args.seconds))


if __name__ == "__main__":
    main()
