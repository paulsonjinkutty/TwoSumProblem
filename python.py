def twoSum(nums, target):
    # for i in range(len(nums)) gives ERROR index out Of Bounds
    # adding j loop - i is compared with every other index in the list (fetched by j)
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j

print(twoSum([2,3,4], 6))