"""Day 5：斐波那契数列

生成前 n 项斐波那契数列：从 0、1 开始，每一项等于前两项之和。
"""


def fibonacci(n: int) -> list[int]:
    """返回前 n 项斐波那契数列。"""
    if n <= 0:
        return []
    result = [0]
    if n == 1:
        return result
    result.append(1)
    while len(result) < n:
        result.append(result[-1] + result[-2])
    return result


def main() -> None:
    print(fibonacci(10))


if __name__ == "__main__":
    # 自测
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(2) == [0, 1]
    assert fibonacci(5) == [0, 1, 1, 2, 3]
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert fibonacci(10)[-1] == 34
    main()
