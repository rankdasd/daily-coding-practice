"""Day 11：快速排序

对一个数字列表排序：选一个基准数（这里取中间元素），把比它小的放左边、
比它大的放右边，再对左右两边递归做同样的事，最后拼起来就是有序列表。
和 Day 8 的冒泡排序、Day 9 的插入排序、Day 10 的选择排序相比，快速排序
用的是分治思路，大列表上快得多，是最常用的排序之一。
"""


def quicksort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    if len(numbers) <= 1:
        return list(numbers)
    pivot = numbers[len(numbers) // 2]
    left = [x for x in numbers if x < pivot]
    middle = [x for x in numbers if x == pivot]
    right = [x for x in numbers if x > pivot]
    return quicksort(left) + middle + quicksort(right)


def main() -> None:
    print(quicksort([5, 2, 9, 1, 7, 3]))
    print(quicksort([3, 1, 2]))
    print(quicksort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert quicksort([]) == []
    assert quicksort([1]) == [1]
    assert quicksort([3, 1, 2]) == [1, 2, 3]
    assert quicksort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert quicksort([1, 2, 3]) == [1, 2, 3]
    assert quicksort([3, 2, 1]) == [1, 2, 3]
    assert quicksort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert quicksort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    quicksort(original)
    assert original == [3, 1, 2]
    main()
