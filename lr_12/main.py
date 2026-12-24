P = 0.5
HIGH, LOW, CONTRACT = 44, -25, 12
COST = 5
SENS, FALSE_POS = 0.82, 0.28


def tree(p):
    if p < 0 or p > 1:
        raise ValueError("Probability must be from 0 to 1")
    print("\np =", p)
    gross = 0
    for name, a, b in [("positive", SENS, FALSE_POS), ("negative", 1 - SENS, 1 - FALSE_POS)]:
        mass = p * a + (1 - p) * b
        if mass == 0:
            print(name, "impossible")
            continue
        post = p * a / mass
        launch = post * HIGH + (1 - post) * LOW
        gross += mass * max(launch, CONTRACT)
        print(name, "mass", round(mass, 4), "P(H)", round(post, 6), "launch", round(launch, 4),
              "->", "launch" if launch > CONTRACT else "contract")
    values = [CONTRACT, p * HIGH + (1 - p) * LOW, gross - COST]
    print("E [contract, launch, pilot]:", [round(v, 4) for v in values])
    print("Best:", ["contract", "launch", "pilot"][values.index(max(values))])
    print("Max pilot price:", round(gross - max(values[:2]), 4))


tree(P)
tree(0)
