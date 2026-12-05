from math import isqrt, cos, sin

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

def get_coors(p: int) -> tuple:
    x = round(p * cos(p))
    y = round(p * sin(p))

    return (x, y)

if __name__ == "__main__":
    primes = first_n_primes(10)
    print(primes)