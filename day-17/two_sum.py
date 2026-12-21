"""Day 17: two sum with a hash map.

Given a list of numbers and a target, return the indices of the two
numbers that add up to the target, or None if no such pair exists.
"""


def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return (seen[complement], i)
        seen[value] = i
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 100) is None
    assert two_sum([], 0) is None
    print("two_sum([2, 7, 11, 15], 9) =", two_sum([2, 7, 11, 15], 9))
    print("All tests passed.")
