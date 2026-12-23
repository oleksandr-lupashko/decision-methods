NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
EXTRA_DAYS = [2, 3, 1, 1]

BUDGET = 32
MIN_QUALITY = 80
MAX_DAYS = 10


def check(title, extra, max_days):
    print(f"\n{title}, T = {max_days}")
    admissible = []
    for i in range(len(MATRIX)):
        cost, quality, days = MATRIX[i]
        if cost < 0 or quality < 0 or quality > 100 or days < 0:
            raise ValueError(f"Invalid row {i}")
        slacks = [BUDGET - cost, quality - MIN_QUALITY, max_days - days - extra[i]]
        change = [max(0, -s) for s in slacks]
        print(i, NAMES[i], "slacks:", slacks, "change:", change)
        if min(slacks) >= 0:
            admissible.append(i)
    print("Admissible indices:", admissible)


print("Morphological table")
print("Own staff: 0 Two cameras, 1 One scanner")
print("Contractor: 3 Mobile team (cameras), 2 Service (scanner)")

for max_days in [MAX_DAYS - 1, MAX_DAYS, MAX_DAYS + 1]:
    check("Base state", [0, 0, 0, 0], max_days)
    check("Glossy and large sheets", EXTRA_DAYS, max_days)