def twoSum(nums, target):
    # for i in range(len(nums)) gives ERROR index out Of Bounds
    for i in range(len(nums)- 1):
        if nums[i] + nums[i+1] == target:
            return i, i+1

print(twoSum([2,7,3], 9))