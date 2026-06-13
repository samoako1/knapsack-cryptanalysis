import sys
import os
import matplotlib.pyplot as plt


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.merkle_hellman import generate_merkle_hellman, encrypt, generate_message
from src.knapsack_generator import generate_superincreasing, generate_random_knapsack
from src.density import knapsack_density
from src.lll_attack import lll_subset_sum_attack

def test_merkle_hellman():

    n = 10

    private, q, r, public = generate_merkle_hellman(n)

    message = generate_message(n)

    ciphertext = encrypt(public, message)

    print("=== Merkle-Hellman Test ===")
    print("Private key:", private)
    print("Public key:", public)
    print("Message:", message)
    print("Ciphertext:", ciphertext)

    expected = sum([m*w for m,w in zip(message, public)])

    if ciphertext == expected:
        print("Encryption Test: PASSED")
    else:
        print("Encryption Test: FAILED")


def test_density():

    print("\n=== Density Test ===")

    for i in range(3):

        seq = generate_superincreasing(10)

        d = knapsack_density(seq)

        print("Instance", i)
        print("Sequence:", seq)
        print("Density:", d)
        print()

def test_lll_attack():

    print("\n=== LLL Attack Test ===")

    n = 20

    private, q, r, public = generate_merkle_hellman(n)
    message = generate_message(n)
    ciphertext = encrypt(public, message)

    recovered = lll_subset_sum_attack(public, ciphertext)

    print("Message:   ", message)
    print("Recovered: ", recovered)

    if recovered == message:
        print("SUCCESS")
    else:
        print("FAIL")

def test_random_single():
    print("\n=== LLL Attack on Random Knapsack ===")
    n = 20

    weights = generate_random_knapsack(n, max_val=1000)
    message = generate_message(n)
    target = encrypt(weights, message)
    
    recovered = lll_subset_sum_attack(weights, target)

    print("Weights:      ", weights)
    print("Message:      ", message)
    print("Recovered:    ", recovered)
    
    if recovered == message:
        print("Result:     SUCCESS")
    else:
        print("Result:     FAIL")

def test_lll_multiple():

    print("\n=== LLL Success Rate Test ===")

    n = 20
    trials = 20
    success = 0

    for _ in range(trials):
        private, q, r, public = generate_merkle_hellman(n)
        message = generate_message(n)
        ciphertext = encrypt(public, message)

        recovered = lll_subset_sum_attack(public, ciphertext)

        if recovered == message:
            success += 1

    print(f"n={n}, success rate={success}/{trials}")

def test_lll_sizes():

    print("\n=== LLL Attack by Size ===")

    for n in [8, 12, 16, 20, 24]:

        trials = 20
        success = 0

        for _ in range(trials):
            private, q, r, public = generate_merkle_hellman(n)
            message = generate_message(n)
            ciphertext = encrypt(public, message)

            recovered = lll_subset_sum_attack(public, ciphertext)

            if recovered == message:
                success += 1

        print(f"n={n}, success rate={success}/{trials}")
       

def test_random_knapsack_sizes():

    print("\n=== LLL Attack on Random Knapsack by Size ===")

    for n in [8, 12, 16, 20, 24]:

        trials = 20
        success = 0

        for _ in range(trials):
            weights = generate_random_knapsack(n, max_val=1000)
            message = generate_message(n)
            target = encrypt(weights, message)

            recovered = lll_subset_sum_attack(weights, target)

            if recovered == message:
                success += 1

        print(f"n={n}, success rate={success}/{trials}")


sizes = [8, 12, 16, 20, 24]
structured = [1.0, 0.95, 1.0, 0.90, 0.85]   # replace with your real values
random_rates = [1.0, 0.45, 0.05, 0.0, 0.0] # replace with your real values

plt.plot(sizes, structured, marker='o', label='Structured Knapsack')
plt.plot(sizes, random_rates, marker='o', label='Random Knapsack')

plt.xlabel("Knapsack Size (n)")
plt.ylabel("Attack Success Rate")
plt.title("LLL Attack Success: Structured vs Random Knapsack")
plt.ylim(0, 1.05)
plt.legend()
plt.show()

     



test_merkle_hellman()
test_density()
test_lll_attack()
test_lll_multiple()
test_lll_sizes()
test_random_knapsack_sizes()
test_random_single()