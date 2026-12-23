NAMES = ["Two cameras", "One scanner", "Service", "Mobile team"]
MATRIX = [[25, 83, 7], [18, 73, 14], [43, 96, 6], [29, 88, 9]]
BUDGET = 32
MIN_QUALITY = 80
MAX_DAYS = 19


def rank(mobile_quality):
    print("\nMobile team quality:", mobile_quality)
    scores = {}
    for i, (cost, quality, days) in enumerate(MATRIX):
        if i == 3:
            quality = mobile_quality
        if days > MAX_DAYS:
            raise ValueError("Days out of scale")
        if cost > BUDGET or quality < MIN_QUALITY:
            print(i, NAMES[i], "rejected")
            continue
        z_cost = (BUDGET - cost) / BUDGET
        z_quality = (quality - MIN_QUALITY) / (100 - MIN_QUALITY)
        z_days = (MAX_DAYS - days) / MAX_DAYS
        scores[i] = 0.4 * z_cost + 0.4 * z_quality + 0.2 * z_days
        print(i, NAMES[i], round(scores[i], 6))
    print("Leader:", [i for i in scores if scores[i] == max(scores.values())])


for quality in [88, 87, 86, 82, 79]:
    rank(quality)
