"""Day 3: lightning distance CLI.

Count the seconds between the flash and the thunder.
Light arrives almost instantly; sound travels about 343 m/s at 20 C.
    distance (m) = speed of sound (m/s) * seconds
"""

import argparse

# Speed of sound in dry air, approx: v = 331.3 + 0.606 * T (T in Celsius)
