import random

def generate_superincreasing(n):
    seq = []
    total = 1

    for _ in range(n):
        next_val = random.randint(total + 1, total * 2)
        seq.append(next_val)
        total += next_val

    return seq


def generate_random_knapsack(n, max_val=1000):
    return [random.randint(1, max_val) for _ in range(n)]