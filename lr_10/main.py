NAMES = ["Seasonal", "Regular", "Contract"]
MATRIX = [[8, 27, 38], [15, 22, 30], [19, 19, 19]]
P = [0.15, 0.55, 0.3]
THRESHOLD = 15


def mean(values, p):
    return sum(v * k for v, k in zip(values, p))


def leaders(values):
    return [i for i, v in enumerate(values) if abs(v - max(values)) < 1e-9]


if min(P) < 0 or abs(sum(P) - 1) > 1e-9:
    raise ValueError("Probabilities must have sum 1")

means = [mean(row, P) for row in MATRIX]
for i, row in enumerate(MATRIX):
    variance = mean([(x - means[i]) ** 2 for x in row], P)
    tail = sum(k for x, k in zip(row, P) if x < THRESHOLD)
    print(i, NAMES[i], "E =", round(means[i], 3), "Var =", round(variance, 4),
          "P(loss) =", round(tail, 2))
print("Leader:", leaders(means))
evpi = mean([max(column) for column in zip(*MATRIX)], P) - max(means)
print("EVPI:", round(evpi, 4))

previous = None
for k in range(1001):
    a = k / 1000
    p = [a, (1 - a) * 11 / 17, (1 - a) * 6 / 17]
    best = leaders([mean(row, p) for row in MATRIX])
    if best != previous:
        print("From weak demand probability", a, "leader", best)
        previous = best
