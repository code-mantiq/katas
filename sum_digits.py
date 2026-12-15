def sum_digits (nums):
    total = 0
    for digit in str(nums):
        if digit.isdigit():
            total += int(digit)
    return total

print (sum_digits (501))

print (sum_digits (2.34))
