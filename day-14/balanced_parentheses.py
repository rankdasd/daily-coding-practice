"""Day 14：用栈判断括号是否匹配

给一个只含括号的字符串，判断它的括号是否正确配对：每种左括号
都要有同种的右括号按相反的顺序闭合。用一个栈来记还没闭合的左括
号：遇到左括号就压栈，遇到右括号就弹出栈顶比对，配不上或者栈空
了就说明不匹配；最后栈空才算完全匹配。
"""


def is_balanced(text: str) -> bool:
    """括号是否正确配对：()、[]、{} 三种，顺序也要对上。"""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


def main() -> None:
    print(is_balanced("()[]{}"))
    print(is_balanced("([)]"))
    print(is_balanced("{[]}"))


if __name__ == "__main__":
    # 自测
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(((") is False
    assert is_balanced("())") is False
    assert is_balanced("}{") is False
    assert is_balanced("a(b)c") is True
    main()
