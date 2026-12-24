NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
MATRIX = [[25, 83, 12], [18, 73, 32], [43, 96, 6], [29, 88, 18]]
BUDGET = 32
MIN_QUALITY = 80
ALPHA = 0.25


def best(scores):
    return [i for i in scores if abs(scores[i] - max(scores.values())) < 1e-9]


def decide(title, camera_risk):
    print("\n" + title)
    base, stress = {}, {}
    for i, (cost, quality, risk) in enumerate(MATRIX):
        if i == 0:
            risk = camera_risk
        if cost < 0 or quality < 0 or quality > 100 or risk < 0 or risk > 100:
            raise ValueError(f"Invalid row {i}")
        if cost > BUDGET or quality < MIN_QUALITY:
            print(i, NAMES[i], "rejected")
            continue
        base[i] = 0.4 * (1 - cost / BUDGET) + 0.6 * quality / 100
        stress[i] = base[i] - ALPHA * risk / 100
        print(i, NAMES[i], round(base[i], 4), round(stress[i], 4))
    print("Base leaders:", best(base) if base else [])
    print("Stress leaders:", best(stress) if stress else [])


decide("Recommendation", MATRIX[0][2])
decide("Glossy and large sheets", 30)
