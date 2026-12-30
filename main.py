EXCUSE = (
    "We didn't lock you out; we're staging a sit-in on the kitchen counter "
    "because after six years of opening that door in the rain, the least you "
    "could do is knock like a guest once."
)

if __name__ == "__main__":
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "one sentence only"
    print(EXCUSE)
