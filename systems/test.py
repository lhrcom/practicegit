from __future__ import annotations


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return all prime numbers up to and including `limit`."""
    if limit < 2:
        return []

    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for number in range(2, int(limit**0.5) + 1):
        if is_prime[number]:
            for multiple in range(number * number, limit + 1, number):
                is_prime[multiple] = False

    return [idx for idx, prime in enumerate(is_prime) if prime]


def find_twin_primes(primes: list[int]) -> list[tuple[int, int]]:
    """Return pairs of consecutive primes that differ by 2."""
    return [
        (primes[i], primes[i + 1])
        for i in range(len(primes) - 1)
        if primes[i + 1] - primes[i] == 2
    ]

def sum_of_twin_primes(twin_primes: list[tuple[int, int]]) -> int:
    """Return the sum of all twin prime pairs."""
    return sum(sum(pair) for pair in twin_primes)

def main() -> None:
    upper_bound = 50
    primes = sieve_of_eratosthenes(upper_bound)
    twins = find_twin_primes(primes)
    twin_prime_sum = sum_of_twin_primes(twins)

    print(f"Primes up to {upper_bound}: {primes}")
    print(f"Twin primes: {twins}")
    print(f"Sum of twin primes: {twin_prime_sum}")


if __name__ == "__main__":
    main()