"""Day 2: power bank runtime calculator.

How long will a power bank keep a device alive?
    energy (Wh)  = capacity (mAh) * cell voltage (V) / 1000
    runtime (h)  = energy (Wh) * efficiency / device power (W)
"""

# Typical lithium-ion cell voltage; power bank mAh ratings are quoted at this voltage
CELL_VOLTAGE_V: float = 3.7
EFFICIENCY: float = 0.85

# Rough typical power draw in watts (estimates; real devices vary)
DEVICES: dict[str, float] = {
    "Phone, screen off": 0.5,
    "LED torch": 0.5,
    "Phone, GPS + screen": 2.5,
    "Small USB fan": 2.5,
}
