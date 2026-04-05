def search_rotated(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1

print(search_rotated([1],0))
