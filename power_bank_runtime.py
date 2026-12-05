"""Day 2: power bank runtime calculator.

How long will a power bank keep a device alive?
    energy (Wh)  = capacity (mAh) * cell voltage (V) / 1000
    runtime (h)  = energy (Wh) * efficiency / device power (W)
"""

# Typical lithium-ion cell voltage; power bank mAh ratings are quoted at this voltage
CELL_VOLTAGE_V: float = 3.7

# Fraction of stored energy that actually reaches the device
# (the rest is lost as heat converting 3.7 V up to USB's 5 V)
EFFICIENCY: float = 0.85

# Rough typical power draw in watts (estimates; real devices vary)
DEVICES: dict[str, float] = {
    "Phone, screen off": 0.5,
    "LED torch": 1.0,
    "Phone, GPS + screen": 2.5,
    "Small USB fan": 2.5,
}


def energy_wh(capacity_mah: float, voltage_v: float = CELL_VOLTAGE_V) -> float:
    """Convert a battery's mAh rating to stored energy in watt-hours."""
    if capacity_mah <= 0 or voltage_v <= 0:
        raise ValueError("capacity and voltage must be positive")
    return capacity_mah * voltage_v / 1000


def runtime_hours(
    capacity_mah: float, load_w: float, efficiency: float = EFFICIENCY
) -> float:
    """Return hours a power bank can run a device drawing load_w watts."""
    if load_w <= 0:
        raise ValueError("load must be positive")
    if not 0 < efficiency <= 1:
        raise ValueError("efficiency must be between 0 and 1")
    return energy_wh(capacity_mah) * efficiency / load_w


def format_hours(hours: float) -> str:
    """Turn 31.45 into '31h 27m'."""
    total_minutes = round(hours * 60)
    h, m = divmod(total_minutes, 60)
    return f"{h}h {m:02d}m"


def main() -> None:
    capacity_mah = 10_000
    usable = energy_wh(capacity_mah) * EFFICIENCY
    print(
        f"Power bank: {capacity_mah:,} mAh = {energy_wh(capacity_mah):.1f} Wh "
        f"({usable:.2f} Wh usable)\n"
    )
    print(f"{'Device':<20} {'Watts':>5}  {'Runtime':>8}")
    print("-" * 36)
    for name, watts in DEVICES.items():
        hours = runtime_hours(capacity_mah, watts)
        print(f"{name:<20} {watts:>5.1f}  {format_hours(hours):>8}")


if __name__ == "__main__":
    main()
