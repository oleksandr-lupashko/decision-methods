MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
EXTREME_ROW = [60, 98, 21]
LOW_QUALITY = [79, 66, 94, 82]
FIXED_BOUNDS = [(0, 60), (0, 100), (0, 30)]


def normalize(title, matrix, bounds=None):
    for row in matrix:
        if min(row) < 0 or row[1] > 100:
            raise ValueError(f"Invalid row {row}")
    if bounds is None:
        bounds = [(min(column), max(column)) for column in zip(*matrix)]
    print(f"\n{title}, bounds: {bounds}")
    for i, row in enumerate(matrix):
        z = []
        for j in range(3):
            low, high = bounds[j]
            if row[j] < low or row[j] > high:
                raise ValueError(f"Value {row[j]} is out of bounds")
            if low == high:
                z.append(0)
            elif j == 1:
                z.append(round((row[j] - low) / (high - low), 3))
            else:
                z.append(round((high - row[j]) / (high - low), 3))
        print(i, z)
    constant = [j for j in range(3) if bounds[j][0] == bounds[j][1]]
    print("Constant columns:", constant)


extended = MATRIX + [EXTREME_ROW]
low_matrix = [[MATRIX[i][0], LOW_QUALITY[i], MATRIX[i][2]] for i in range(4)]

normalize("Relative", MATRIX)
normalize("Relative with extreme row", extended)
normalize("Fixed", MATRIX, FIXED_BOUNDS)
normalize("Fixed with extreme row", extended, FIXED_BOUNDS)
normalize("Lower quality", low_matrix)