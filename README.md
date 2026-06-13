# Knapsack Cryptanalysis Using LLL Lattice Reduction

## Overview

This project investigates the security of knapsack-based cryptosystems.

I implemented:

- Merkle-Hellman knapsack cryptosystem
- Random knapsack instances
- Density analysis
- LLL lattice reduction attack

The goal was to compare how hidden structure affects cryptographic security.

## Results

The LLL attack successfully recovered encrypted messages from structured Merkle-Hellman instances at a much higher rate than from random knapsack instances.

This supports prior research showing that hidden structure can introduce vulnerabilities even when a problem is theoretically hard.

## Project Structure

src/
- merkle_hellman.py
- knapsack_generator.py
- density.py
- lll_attack.py

experiments/
- run_experiments.py

## Technologies

- Python
- fpylll
- Lattice Reduction
- Cryptography

## References

- Merkle & Hellman (1978)
- Shamir (1984)
- Lagarias & Odlyzko (1985)