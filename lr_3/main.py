NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
QUALITY = [83, 73, 96, 88]
LOW_QUALITY = [79, 66, 94, 82]

THRESHOLD = 75
TARGET = 90


def value(q):
    if TARGET <= THRESHOLD or q < 0 or q > 100:
        raise ValueError("Invalid data")
    return min(1, max(0, (q - THRESHOLD) / (TARGET - THRESHOLD)))


reached = []
for i in range(len(NAMES)):
    v = value(QUALITY[i])
    low = value(LOW_QUALITY[i])
    print(i, NAMES[i], "v =", round(v, 3), "interval:", round(low, 3), "-", round(v, 3))
    if v == 1:
        reached.append(i)

print("Reached target:", reached)
for q in [THRESHOLD, (THRESHOLD + TARGET) / 2, TARGET]:
    print("v(", q, ") =", value(q))