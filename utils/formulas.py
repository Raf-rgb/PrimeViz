from math import isqrt

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, isqrt(n) + 1))

def first_n_primes(n: int):
    primes    = []
    candidate = 2

    while len(primes) < n:
        if is_prime(candidate):
            primes.append(candidate)

        candidate += 1

    return primes

if __name__ == "__main__":
    primes = first_n_primes(10)
    print(primes)