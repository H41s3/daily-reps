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
