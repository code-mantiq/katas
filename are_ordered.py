def are_ordered (nums):
    if not nums:
        return False
    return nums == sorted(nums)

print (are_ordered([5, 3, 9, 1, 2]))
print (are_ordered([]))
print (are_ordered([2, 4, 6, 8]))

