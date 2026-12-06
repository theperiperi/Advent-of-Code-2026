import os
from collections import defaultdict


def a(nums):
    ans = 1

    counts = defaultdict(int)
    for num in nums:
        counts[num] += 1
    for num in sorted(counts, key=counts.get, reverse=True)[:3]:
        ans *= num
    return ans



def load_nums():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return [int(line) for line in f if line.strip()]


if __name__ == "__main__":
    nums = load_nums()
    print(a(nums))
