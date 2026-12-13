"""Day 12：归并排序

对一个数字列表排序：把列表从中间切成两半，各自排好序，再把两个有序
列表合并成一个。合并时每次取两边较小的那个，保证结果有序。和 Day 11
的快速排序一样用分治思路，但归并排序是先分到底再合并，任何情况下
都稳定地分两半，最坏情况也一样快。
"""


def merge_sort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    if len(numbers) <= 1:
        return list(numbers)
    mid = len(numbers) // 2
    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    print(merge_sort([5, 2, 9, 1, 7, 3]))
    print(merge_sort([3, 1, 2]))
    print(merge_sort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert merge_sort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    merge_sort(original)
    assert original == [3, 1, 2]
    main()
