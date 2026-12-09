def find_in_rotated_sorted_array(nums, target):
    min_index = min_idx(nums)

    left = binary_search(nums, 0, min_index - 1, target)
    right = binary_search(nums, min_index, len(nums) - 1, target)

    if left == -1:
        return right
    else:
        return left


def min_idx(nums):
    l, r = 0, len(nums) - 1

    while l < r:
        mid = (l + r) // 2

        if nums[mid] > nums[r]:
            l = mid + 1
        else:
            r = mid

    return l


def binary_search(nums, l, r, target):
    while l <= r:
        mid = (l + r) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            r = mid - 1
        else:
            l = mid + 1

    return -1
