"""Day 10：选择排序

对一个数字列表排序：每一轮从还没排好的部分里找出最小的元素，
把它和这部分的第一个元素交换位置，一轮定好一个数，直到整个列表有序。
和 Day 8 的冒泡排序、Day 9 的插入排序是同一类基础排序：冒泡是把大的往后换，
插入是把小的往前插，选择是每次挑出最小的放到前面，都适合小列表。
"""


def selection_sort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    result = list(numbers)
    for i in range(len(result)):
        smallest = i
        for j in range(i + 1, len(result)):
            if result[j] < result[smallest]:
                smallest = j
        result[i], result[smallest] = result[smallest], result[i]
    return result


def main() -> None:
    print(selection_sort([5, 2, 9, 1, 7, 3]))
    print(selection_sort([3, 1, 2]))
    print(selection_sort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert selection_sort([]) == []
    assert selection_sort([1]) == [1]
    assert selection_sort([3, 1, 2]) == [1, 2, 3]
    assert selection_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert selection_sort([1, 2, 3]) == [1, 2, 3]
    assert selection_sort([3, 2, 1]) == [1, 2, 3]
    assert selection_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert selection_sort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    selection_sort(original)
    assert original == [3, 1, 2]
    main()
