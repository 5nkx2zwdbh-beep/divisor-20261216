#!/usr/bin/env python3
"""128 big numbers divisor sum: fastest Python.

Factor with Miller-Rabin + Pollard-Brent rho, then sigma from the
prime exponents. Reads /input/<id>.in, writes /output/<id>.out;
stdin/stdout locally. Hand-written 2026-12-16.
Sample: sigma(360) = 1170, verified locally.
"""
import os
import sys
from collections import Counter
from math import gcd
from pathlib import Path
from random import Random

SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
rng = Random(16122026)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in SMALL:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    while True:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
        m, g, r, q = 128, 1, 1, 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, acc):
    if n == 1:
        return
    if is_prime(n):
        acc.append(n)
        return
    d = rho(n)
    factor(d, acc)
    factor(n // d, acc)


def sigma(x):
    acc = []
    factor(x, acc)
    total = 1
    for p, e in Counter(acc).items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def solve_text(text):
    nums = [int(t) for t in text.split()]
    if not nums:
        return ""
    xs = nums[1:1 + nums[0]]
    return "".join(f"{sigma(x)}\n" for x in xs)


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    sources = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if not sources:
        sys.stdout.write(solve_text(sys.stdin.read()))
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    for src in sources:
        (out_dir / (src.stem + ".out")).write_text(
            solve_text(src.read_text()), encoding="utf-8")


if __name__ == "__main__":
    main()
