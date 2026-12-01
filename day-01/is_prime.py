"""Day 1: 素数判断

判断一个整数是否为素数（质数）。
做法：小于 2 不是素数；2 是素数；偶数（除 2 外）不是素数；
其余只需试除到 sqrt(n) 的奇数即可。
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


if __name__ == "__main__":
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    print("全部自测通过")
    print([n for n in range(2, 30) if is_prime(n)])
