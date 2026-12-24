from itertools import product

ITEMS = [[3, 5, 8], [4, 5, 7], [5, 2, 8], [2, 3, 6]]
BUDGET = 8
TIME = 8


def solve(title, need_focus):
    if BUDGET < 0 or TIME < 0:
        raise ValueError("Limits must be non-negative")
    packages = []
    for x in product([0, 1], repeat=4):
        cost, time, value = [sum(x[i] * ITEMS[i][k] for i in range(4)) for k in range(3)]
        if need_focus and x[2] > x[3]:
            continue
        if cost <= BUDGET and time <= TIME:
            chosen = [i for i in range(4) if x[i]]
            packages.append((value, chosen, BUDGET - cost, TIME - time))
    best = max(p[0] for p in packages)
    print("\n" + title)
    for value, chosen, money_left, time_left in packages:
        print(chosen, "value", value, "reserve", money_left, time_left)
    print("Best:", best, [p[1] for p in packages if p[0] == best])


def check():
    table = {(0, 0): 0}
    for cost, time, value in ITEMS:
        for (c, t), v in list(table.items()):
            key = (c + cost, t + time)
            if key[0] <= BUDGET and key[1] <= TIME:
                table[key] = max(table.get(key, 0), v + value)
    print("\nCheck (dynamic programming):", max(table.values()))


solve("Base", False)
check()
solve("Export requires Focus", True)
