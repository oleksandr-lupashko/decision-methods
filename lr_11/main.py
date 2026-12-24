MATRIX = [[8, 27, 38], [15, 22, 30], [19, 19, 19]]
EARLY_END = [2, 10, 19]
ALPHA = 0.5


def leaders(values, choose=max):
    return [i for i, v in enumerate(values) if abs(v - choose(values)) < 1e-9]


def hurwicz(matrix, alpha):
    return [alpha * max(row) + (1 - alpha) * min(row) for row in matrix]


def rules(title, matrix):
    if ALPHA < 0 or ALPHA > 1:
        raise ValueError("Alpha must be from 0 to 1")
    ideal = [max(column) for column in zip(*matrix)]
    wald = [min(row) for row in matrix]
    regret = [max(ideal[j] - row[j] for j in range(len(row))) for row in matrix]
    laplace = [sum(row) / len(row) for row in matrix]
    print("\n" + title)
    print("Wald:", wald, leaders(wald))
    print("Regret:", regret, leaders(regret, min))
    print("Hurwicz:", leaders(hurwicz(matrix, ALPHA)))
    print("Laplace:", leaders(laplace))
    previous = None
    for k in range(1001):
        best = leaders(hurwicz(matrix, k / 1000))
        if best != previous:
            print("From alpha", k / 1000, "Hurwicz leader", best)
            previous = best


rules("Three scenarios", MATRIX)
rules("Early end of season", [MATRIX[i] + [EARLY_END[i]] for i in range(3)])
