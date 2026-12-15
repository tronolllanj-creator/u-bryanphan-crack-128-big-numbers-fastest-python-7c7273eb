import os
import sys
import math
import random
from collections import Counter

def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for p in small_primes:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard_brent(n: int) -> int:
    if n % 2 == 0:
        return 2
    y = random.randrange(1, n)
    c = random.randrange(1, n)
    m = random.randrange(1, n)
    g = 1
    r = 1
    q = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = (q * abs(x - y)) % n
            g = math.gcd(q, n)
            k += m
        r <<= 1
    if g == n:
        while True:
            ys = (ys * ys + c) % n
            g = math.gcd(abs(x - ys), n)
            if g > 1:
                break
    return g

def trial_division(n: int, limit: int = 1000) -> list[int]:
    factors = []
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]:
        if p > limit:
            break
        while n % p == 0:
            factors.append(p)
            n //= p
    p = 101
    while p <= limit and p * p <= n:
        while n % p == 0:
            factors.append(p)
            n //= p
        p += 2
        if p % 3 == 0:
            p += 2
        if p % 5 == 0:
            p += 2
    return factors, n

factor_cache = {}

def factor(n: int) -> list[int]:
    if n in factor_cache:
        return factor_cache[n][:]
    if n == 1:
        return []
    if is_probable_prime(n):
        factor_cache[n] = [n]
        return [n]
    s = int(math.isqrt(n))
    if s * s == n:
        fac = factor(s)
        result = fac + fac
        factor_cache[n] = result
        return result
    facs, n = trial_division(n, 1000)
    if n == 1:
        factor_cache[n] = facs
        return facs
    if is_probable_prime(n):
        facs.append(n)
        factor_cache[n] = facs
        return facs
    d = pollard_brent(n)
    facs.extend(factor(d))
    facs.extend(factor(n // d))
    facs.sort()
    factor_cache[n] = facs
    return facs

def main():
    input_dir = "/input"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    input_files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
    if not input_files:
        return
    input_file = input_files[0]
    file_path = f"{input_dir}{os.sep}{input_file}"
    
    with open(file_path, 'r') as f:
        data = f.read().strip().split()
    
    if not data:
        return
    
    n = int(data[0])
    numbers = list(map(int, data[1:1+n]))
    
    output_id = os.path.splitext(input_file)[0]
    output_path = os.path.join(output_dir, f"{output_id}.out")
    
    with open(output_path, 'w') as f:
        for num in numbers:
            facs = factor(num)
            facs.sort()
            f.write(' '.join(map(str, facs)) + '\n')

if __name__ == "__main__":
    main()
