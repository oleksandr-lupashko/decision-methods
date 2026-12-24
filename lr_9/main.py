MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
LOW_QUALITY = [79, 66, 94, 82]


def dominates(a, b):
    return a[0] <= b[0] and a[1] >= b[1] and a[2] <= b[2] and a != b


def front(matrix):
    for row in matrix:
        if min(row) < 0 or row[1] > 100:
            raise ValueError("Invalid row")
    return [i for i, b in enumerate(matrix) if not any(dominates(a, b) for a in matrix)]


low = [[MATRIX[i][0], LOW_QUALITY[i], MATRIX[i][2]] for i in range(len(LOW_QUALITY))]

for i, b in enumerate(MATRIX):
    print("Dominators of", i, [j for j, a in enumerate(MATRIX) if dominates(a, b)])
print("Point front:", front(MATRIX))

if len(MATRIX) == 4:
    guaranteed = []
    careful = []
    for i in range(4):
        others = [j for j in range(4) if j != i]
        if not any(dominates(low[j], MATRIX[i]) for j in others):
            guaranteed.append(i)
        if not any(dominates(MATRIX[j], low[i]) for j in others):
            careful.append(i)
    print("Interval front:", guaranteed)
    print("Careful front:", careful)
