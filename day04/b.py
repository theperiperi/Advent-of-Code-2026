import os
from a import min_period


def load():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return "".join(line.strip() for line in f)


if __name__ == "__main__":
    print(min_period(load()))
