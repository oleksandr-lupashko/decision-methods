from math import dist, hypot

NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
WEIGHTS = [4, 4, 2]


def topsis(title, camera_quality):
    matrix = [row[:] for row in MATRIX]
    matrix[0][1] = camera_quality
    if camera_quality > 100 or sum(WEIGHTS) == 0:
        raise ValueError("Invalid data")
    norms = [hypot(*column) for column in zip(*matrix)]
    v = [[row[j] / norms[j] * WEIGHTS[j] / sum(WEIGHTS) for j in range(3)] for row in matrix]
    columns = list(zip(*v))
    ideal = [min(columns[0]), max(columns[1]), min(columns[2])]
    anti = [max(columns[0]), min(columns[1]), max(columns[2])]
    print("\n" + title)
    print("Norms:", [round(x, 6) for x in norms])
    print("Ideal:", [round(x, 6) for x in ideal])
    print("Anti-ideal:", [round(x, 6) for x in anti])
    scores = []
    for i in range(4):
        plus, minus = dist(v[i], ideal), dist(v[i], anti)
        scores.append(minus / (plus + minus))
        print(i, NAMES[i], round(plus, 6), round(minus, 6), round(scores[i], 6))
    print("Leader:", [i for i in range(4) if scores[i] == max(scores)])


topsis("Model", 83)
topsis("Glossy and large sheets", 79)
