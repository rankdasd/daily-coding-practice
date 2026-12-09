"""Day 8：冒泡排序

对一个数字列表排序：反复比较相邻的两个数，把大的往后换，
每一轮把当前最大的数“冒泡”到最后，直到整个列表有序。
和 Day 6 的二分查找正好接上：二分查找要求列表已排序，
冒泡排序就是得到这样一个有序列表的办法之一。
"""


def bubble_sort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    result = list(numbers)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    print(bubble_sort([5, 2, 9, 1, 7, 3]))
    print(bubble_sort([3, 1, 2]))
    print(bubble_sort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert bubble_sort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    bubble_sort(original)
    assert original == [3, 1, 2]
    main()
