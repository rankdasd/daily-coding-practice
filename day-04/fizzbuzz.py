"""Day 4：FizzBuzz

对 1 到 n 的每个数：能被 3 整除输出 "Fizz"，能被 5 整除输出 "Buzz"，
同时能被 3 和 5 整除输出 "FizzBuzz"，其余输出数字本身。
"""


def fizzbuzz(n: int) -> list[str]:
    """返回 1 到 n 的 FizzBuzz 结果列表。"""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def main() -> None:
    for line in fizzbuzz(30):
        print(line)


if __name__ == "__main__":
    # 自测
    assert fizzbuzz(1) == ["1"]
    assert fizzbuzz(3) == ["1", "2", "Fizz"]
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert fizzbuzz(15)[2] == "Fizz"
    assert fizzbuzz(15)[4] == "Buzz"
    assert fizzbuzz(15)[14] == "FizzBuzz"
    assert fizzbuzz(0) == []
    main()
