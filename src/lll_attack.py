from fpylll import IntegerMatrix, LLL

def lll_subset_sum_attack(weights, target):

    n = len(weights)

    # scaling factor 
    M = max(weights)

    B = IntegerMatrix(n + 1, n + 1)

    # identity part
    for i in range(n):
        B[i, i] = 1
        B[i, n] = weights[i]

    # last row 
    for j in range(n):
        B[n, j] = 0

    B[n, n] = target

    # scale last column to help LLL
    for i in range(n):
        B[i, n] *= M

    B[n, n] *= M

    # run LLL
    LLL.reduction(B)

    # search for solution
    for i in range(n + 1):

        row = [B[i, j] for j in range(n)]

        # allow small noise instead of strict 
        if all(abs(x) <= 1 for x in row):

            candidate = [abs(x) for x in row]

            # verify it's correct
            if sum(c * w for c, w in zip(candidate, weights)) == target:
                return candidate

    return None