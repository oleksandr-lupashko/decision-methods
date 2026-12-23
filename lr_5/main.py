NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
WEIGHTS = [4, 5, 1]


def normalize():
    result = []
    for row in MATRIX:
        z = []
        for j, column in enumerate(zip(*MATRIX)):
            low, high = min(column), max(column)
            z.append((row[j] - low if j == 1 else high - row[j]) / (high - low))
        result.append(z)
    return result


def scores(weights):
    if min(weights) < 0 or sum(weights) == 0:
        raise ValueError("Invalid weights")
    return [sum(w * v for w, v in zip(weights, z)) / sum(weights) for z in normalize()]


def leaders(values):
    return [i for i, v in enumerate(values) if abs(v - max(values)) < 1e-9]


for title, weights in [("Model", WEIGHTS), ("Glossy and large sheets", [4, 6, 1])]:
    values = scores(weights)
    print(title, weights)
    for i in range(len(NAMES)):
        print(i, NAMES[i], round(values[i], 4))
    print("Leaders:", leaders(values))

stable = []
for k in range(1001):
    q = k / 1000
    if leaders(scores([0.8 * (1 - q), q, 0.2 * (1 - q)])) == [3]:
        stable.append(q)
print("Mobile team leads for quality weight", stable[0], "-", stable[-1])
