def nc_max (nums):
    max = 0
    for num in nums:
        if num > max:
            max = num
    return max
print (nc_max ([3, 2, 7, 5]))

def nc_min (nums):
    if not nums:
        return 0
    
    min = nums[0]
    for num in nums:
        if num < min:
            min = num
    return min
print (nc_min ([3, 9, 5, 7]))

print (nc_max([]))

