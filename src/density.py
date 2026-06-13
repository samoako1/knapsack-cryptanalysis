import math

def knapsack_density(weights):
    n = len(weights)
    max_weight = max(weights)

    return n / math.log2(max_weight)