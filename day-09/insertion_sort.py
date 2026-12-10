"""Day 9：插入排序

对一个数字列表排序：从第二个元素开始，依次把每个元素
插入到前面已排好序的部分里合适的位置，就像整理手里的扑克牌。
和 Day 8 的冒泡排序是同一类基础排序：冒泡是把大的往后换，
插入是把小的往前插，都适合小列表。
"""


def insertion_sort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    result = list(numbers)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def main() -> None:
    print(insertion_sort([5, 2, 9, 1, 7, 3]))
    print(insertion_sort([3, 1, 2]))
    print(insertion_sort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert insertion_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert insertion_sort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    insertion_sort(original)
    assert original == [3, 1, 2]
    main()
