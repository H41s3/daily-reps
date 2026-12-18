import pytest

from lightning import safety_message, speed_of_sound, strike_distance_km


def test_speed_of_sound_at_zero_celsius():
    # At 0 C the temperature term vanishes, leaving the base constant
    assert speed_of_sound(0) == pytest.approx(331.3)


def test_speed_of_sound_at_twenty_celsius():
    # 331.3 + 0.606 * 20 = 343.42
    assert speed_of_sound(20) == pytest.approx(343.42)


def test_distance_nine_seconds_default_temp():
    # 343.42 m/s * 9 s / 1000 = 3.09078 km
    assert strike_distance_km(9) == pytest.approx(3.09078)


def test_distance_hot_day():
    # 352.51 m/s * 45 s / 1000 = 15.86295 km
    assert strike_distance_km(45, temp_c=35) == pytest.approx(15.86295)


def test_zero_seconds_means_zero_distance():
    # Edge case: thunder at the same instant as the flash
    assert strike_distance_km(0) == 0


def test_negative_seconds_raises():
    with pytest.raises(ValueError):
        strike_distance_km(-3)


def test_danger_when_under_thirty_seconds():
    assert safety_message(9).startswith("DANGER")


def test_warning_at_exactly_thirty_seconds():
    # Boundary: 30 is NOT less than 30, so it falls through to WARNING
    assert safety_message(30).startswith("WARNING")
