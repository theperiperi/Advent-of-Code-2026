from a import min_period


def load():
    with open(__import__("os").path.join(__import__("os").path.dirname(__file__), "input.txt")) as f:
        return "".join(line.strip() for line in f)


if __name__ == "__main__":
    print(min_period(load()))
