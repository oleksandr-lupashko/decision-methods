MATRIX = [[0.77, 0.74], [0.67, 0.85], [0.93, 0.55]]
Q = 0.4


def scores(matrix, q):
    return [q * x + (1 - q) * y for x, y in matrix]


def leaders(matrix, q):
    values = scores(matrix, q)
    return [i for i, v in enumerate(values) if abs(v - max(values)) < 1e-9]


def check(title, matrix):
    if Q < 0 or Q > 1:
        raise ValueError("q must be from 0 to 1")
    print("\n" + title)
    print("Scores:", [round(v, 4) for v in scores(matrix, Q)])
    print("Leaders:", leaders(matrix, Q))
    for i, j in [(0, 1), (1, 2), (0, 2)]:
        top = matrix[j][1] - matrix[i][1]
        bottom = (matrix[i][0] - matrix[i][1]) - (matrix[j][0] - matrix[j][1])
        if bottom and 0 <= top / bottom <= 1:
            print("Crossing", i, j, round(top / bottom, 6))
    for q in [max(0, Q - 0.1), min(1, Q + 0.1)]:
        print("q =", round(q, 2), "leaders", leaders(matrix, q))


check("Base", MATRIX)
check("Glossy and large sheets", [MATRIX[0], [0.60, 0.85], MATRIX[2]])
