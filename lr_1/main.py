NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]

MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]

BUDGET = 32
MIN_QUALITY = 80

STRESS_QUALITY = [79, 66, 94, 82]


def check(title, qualities):
    print(title)
    admissible = []
    for i in range(len(MATRIX)):
        cost = MATRIX[i][0]
        quality = qualities[i]
        ok = cost <= BUDGET and quality >= MIN_QUALITY
        print(i, NAMES[i], cost, quality, "yes" if ok else "no")
        if ok:
            admissible.append(i)
    print("Admissible indices:", admissible)
    print()


check("Base state", [row[1] for row in MATRIX])
check("Stress state (assumption)", STRESS_QUALITY)