"""Day 2：回文判断

判断一个字符串去掉标点、空格并忽略大小写后，正读和反读是否相同。
"""


def is_palindrome(text: str) -> bool:
    """忽略大小写、空格和标点后，判断 text 是否为回文。"""
    cleaned = "".join(ch for ch in text.lower() if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    samples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "No 'x' in Nixon",
        "hello",
        "上海自来水来自海上",
    ]
    for sample in samples:
        print(f"{sample!r}: {is_palindrome(sample)}")


if __name__ == "__main__":
    # 自测
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("上海自来水来自海上") is True
    main()
