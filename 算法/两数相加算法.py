def twoSum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

# 示例
nums = [2, 7, 11, 15,12,23,44,55,66,77,88,9,1]
target = 9
print(twoSum(nums, target))
# 输出: [0, 1]