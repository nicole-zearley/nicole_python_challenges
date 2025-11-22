def find_max(nums: list[int | float]) -> int | float:
    max_num= nums[0]
    for num in nums:
        if num > max_num:
            max_num = num
    return max_num
result = find_max([1, 3, 5, 70, 90, 82, 101])

print(result)

       
