import random
from math import gcd
from .knapsack_generator import generate_superincreasing


def generate_merkle_hellman(n):

    w = generate_superincreasing(n)
    total = sum(w)

    q = random.randint(total + 1, total * 2)

    r = random.randint(2, q - 1)
    while gcd(r, q) != 1:
        r = random.randint(2, q - 1)

    public_key = [(r * wi) % q for wi in w]

    return w, q, r, public_key

def generate_message(n):

    return [random.randint(0,1) for _ in range(n)]

def encrypt(public_key, message):

    ciphertext = 0

    for bit, weight in zip(message, public_key):
        ciphertext += bit * weight

    return ciphertext