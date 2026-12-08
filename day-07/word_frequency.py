"""Day 7：字典统计词频

统计一段文本中每个单词出现的次数：先把文本转成小写、去掉标点，
再用字典（collections.Counter）计数，最后按出现次数从高到低排序。
"""


import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    """返回单词到出现次数的字典，按次数从高到低、单词字母顺序排序。"""
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = Counter(words)
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """返回出现次数最多的前 n 个单词（单词，次数）。"""
    return list(word_frequency(text).items())[:n]


def main() -> None:
    text = "the cat sat on the mat the cat is happy and the dog is happy too"
    print(word_frequency(text))
    print(top_words(text, 3))


if __name__ == "__main__":
    # 自测
    assert word_frequency("") == {}
    assert word_frequency("hello") == {"hello": 1}
    assert word_frequency("a a b") == {"a": 2, "b": 1}
    assert word_frequency("Hello, hello! HELLO.") == {"hello": 3}
    assert word_frequency("one two three two one one") == {
        "one": 3,
        "two": 2,
        "three": 1,
    }
    assert top_words("a a b c c c", 2) == [("c", 3), ("a", 2)]
    assert top_words("a b", 5) == [("a", 1), ("b", 1)]
    main()
