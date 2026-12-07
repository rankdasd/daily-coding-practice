"""Day 6：二分查找

在一个已排序的列表中查找目标值，每次取中间元素比较，
比目标大就往左半边找，比目标小就往右半边找，直到找到或区间为空。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """返回 target 在 sorted_list 中的下标，找不到返回 -1。"""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13, 15]
    for target in [7, 1, 15, 4, 16]:
        index = binary_search(numbers, target)
        print(f"{target}: {index}")


if __name__ == "__main__":
    # 自测
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 0) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    main()
