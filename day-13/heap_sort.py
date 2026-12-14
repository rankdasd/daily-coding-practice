"""Day 13：堆排序

对一个数字列表排序：先把列表建成一个最大堆（每个父节点都不小于它的
两个子节点），然后反复把堆顶的最大值换到列表末尾，再把剩下的部分重
新整理成堆。堆顶永远是当前最大值，所以每次取出的都是剩下的最大数。
"""


def heap_sort(numbers: list[int]) -> list[int]:
    """返回排序后的新列表，不改动原列表。"""
    arr = list(numbers)
    n = len(arr)

    def sift_down(start: int, end: int) -> None:
        """把 arr[start] 向下沉，直到它不小于两个子节点为止。"""
        root = start
        while True:
            child = 2 * root + 1
            if child > end:
                break
            if child + 1 <= end and arr[child] < arr[child + 1]:
                child += 1
            if arr[root] < arr[child]:
                arr[root], arr[child] = arr[child], arr[root]
                root = child
            else:
                break

    # 从最后一个有子节点的父节点开始，向上建成最大堆。
    for start in range(n // 2 - 1, -1, -1):
        sift_down(start, n - 1)
    # 每次把堆顶最大值换到末尾，再整理剩下的堆。
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(0, end - 1)
    return arr


def main() -> None:
    print(heap_sort([5, 2, 9, 1, 7, 3]))
    print(heap_sort([3, 1, 2]))
    print(heap_sort([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([3, 1, 2]) == [1, 2, 3]
    assert heap_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert heap_sort([1, 2, 3]) == [1, 2, 3]
    assert heap_sort([3, 2, 1]) == [1, 2, 3]
    assert heap_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert heap_sort([-1, -5, 0, 2]) == [-5, -1, 0, 2]
    original = [3, 1, 2]
    heap_sort(original)
    assert original == [3, 1, 2]
    main()
