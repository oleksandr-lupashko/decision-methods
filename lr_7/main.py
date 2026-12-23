NAMES = ["Two cameras", "One scanner", "Service"]
LOCAL = [[0.6, 0.3, 0.1], [0.2, 0.5, 0.6], [0.2, 0.2, 0.3]]
PAIRS = [0.5, 2, 4]


def ahp(a12, a13, a23):
    for a in [a12, a13, a23]:
        if a < 1 / 9 or a > 9:
            raise ValueError("Judgment must be from 1/9 to 9")
    matrix = [[1, a12, a13], [1 / a12, 1, a23], [1 / a13, 1 / a23, 1]]
    means = [(r[0] * r[1] * r[2]) ** (1 / 3) for r in matrix]
    w = [m / sum(means) for m in means]
    aw = [sum(a * b for a, b in zip(r, w)) for r in matrix]
    lam = sum(aw[i] / w[i] for i in range(3)) / 3
    cr = abs(lam - 3) / 2 / 0.58
    print("\nPairs:", a12, a13, a23)
    print("Weights:", [round(x, 6) for x in w], "CR:", round(cr, 3))
    print("Residual:", round(max(abs(aw[i] - lam * w[i]) for i in range(3)), 6))
    if cr > 0.1:
        print("No recommendation")
        return
    scores = [sum(a * b for a, b in zip(row, w)) for row in LOCAL]
    for i in range(3):
        print(i, NAMES[i], round(scores[i], 6))
    print("Leader:", [i for i in range(3) if abs(scores[i] - max(scores)) < 1e-9])


ahp(*PAIRS)
ahp(2, 2, 4)
ahp(1, 2, 4)
ahp(2, 8, 4)
