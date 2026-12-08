def count_in_sorted_array(nums, target):
    right = rightmost(nums, target)
    left = leftmost(nums, target)

    if right == -1:
        return 0
    else:
        return right - left + 1

def leftmost(nums, target):
    l, r = 0, len(nums) - 1
    leftmost = -1

    while l <= r:
        mid = (l + r) // 2

        if nums[mid] > target:
            r = mid - 1
        elif nums[mid] < target:
            l = mid + 1
        else:
            leftmost = mid
            r = mid - 1

    return leftmost

def rightmost(nums, target):
    l, r = 0, len(nums) - 1
    rightmost = -1

    while l <= r:
        mid = (l + r) // 2

        if nums[mid] > target:
            r = mid - 1
        elif nums[mid] < target:
            l = mid + 1
        else:
            rightmost = mid
            l = mid + 1

    return rightmost
