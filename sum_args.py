def sum_args (*nums):
    total = 0
    if not nums:
        return total
    for arg in nums:
        total += arg
    return total
print (sum_args (1, 6, 3))
print (sum_args ())

