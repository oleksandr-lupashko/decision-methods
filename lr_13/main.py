NAMES = ["Mixed IDs", "Delay", "Duplicate"]
MATRIX = [[14, 34, 9, 2], [26, 24, 12, 1], [33, 32, 7, 4]]
Q_DEPENDENT = 22


def register(title, matrix):
    print("\n" + title)
    positive = []
    for i, (p, loss, q, cost) in enumerate(matrix):
        if p < 0 or p > 100 or q < 0 or q > 100 or loss < 0 or cost < 0:
            raise ValueError(f"Invalid row {i}")
        before = p * loss / 100
        after = q * loss / 100
        net = before - after - cost
        limit = round(p - 100 * cost / loss, 3) if loss else None
        print(i, NAMES[i], "accept", round(before, 2), "reduce", round(after + cost, 2),
              "net", round(net, 2), "q*", limit)
        if net > 1e-9:
            positive.append(i)
    print("Positive net effect:", positive)


changed = [row[:] for row in MATRIX]
changed[2][2] = Q_DEPENDENT
register("Base", MATRIX)
register("Dependent repeated input", changed)

simple = MATRIX[0][0] * MATRIX[0][1] / 100 + MATRIX[2][0] * MATRIX[2][1] / 100
print("\nExpected loss of risks 0 and 2:", round(simple - 0.10 * 32, 2))
