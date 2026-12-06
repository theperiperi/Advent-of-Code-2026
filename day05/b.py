from a import load, press


def b(buttons, limit=9999):
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for btn in buttons:
            n = press(v, btn)
            if n > limit:
                continue
            if n not in seen:
                seen.add(n)
                stack.append(n)
    return sum(seen)


if __name__ == "__main__":
    print(b(load()))
