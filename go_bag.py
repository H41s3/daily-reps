"""Day 5: go-bag packer (greedy algorithm).

You have to evacuate and your bag can only carry so much weight.
Strategy: sort items by priority (most important first), then pack
each one if it still fits. This is a "greedy" algorithm.
"""

MAX_WEIGHT_KG: float = 8.0

# (name, weight in kg, priority: 1 = most important)
ITEMS: list[tuple[str, float, int]] = [
    ("Sleeping bag", 2.0, 4),
    ("Water, 3 L", 3.0, 1),
    ("First aid kit", 0.5, 2),
    ("Camp stove", 2.5, 6),
    ("Torch + batteries", 0.3, 3),
    ("Power bank", 0.4, 5),
    ("Food, 2 days", 1.5, 2),
]


def pack_bag(
    items: list[tuple[str, float, int]], max_weight: float
) -> tuple[list[str], float]:
    """Greedily pack items by priority without exceeding max_weight.
    Returns the packed item names and their total weight.
    """
    if max_weight <= 0:
        raise ValueError("max_weight must be positive")

    by_priority = sorted(items, key=lambda item: item[2])

    packed: list[str] = []
    total = 0.0
    for name, weight, _priority in by_priority:
        if total + weight <= max_weight:
            packed.append(name)
            total += weight
    return packed, total


def main() -> None:
    packed, total = pack_bag(ITEMS, MAX_WEIGHT_KG)
    print(f"Bag limit: {MAX_WEIGHT_KG} kg\n")
    for name in packed:
        print(f"  [x] {name}")
    left_behind = [name for name, _w, _p in ITEMS if name not in packed]
    for name in left_behind:
        print(f"  [ ] {name}")
    print(f"\nPacked {len(packed)} of len(ITEMS), {total:.1f} kg")


if __name__ == "__main__":
    main()
