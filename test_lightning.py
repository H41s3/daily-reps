import pytest

from lightning import safety_message, speed_of_sound, strike_distance_km


def test_speed_of_sound_at_zero_celsius():
    # At 0 C the temperature term vanishes, leaving the base constant
    assert speed_of_sound(0) == pytest.approx(331.3)


def test_speed_of_sound_at_twenty_celsius():
    # 331.3 + 0.606 * 20 = 343.42
    assert speed_of_sound(20) == pytest.approx(343.42)
