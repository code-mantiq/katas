def is_leap_year (year):   

    if year % 4 == 0 and year % 100 == 0 and year % 400 == 0 or year % 4 == 0 and year % 100 != 0 and year % 400 != 0:
        return True
    else:
        return False


print (is_leap_year (2000))
print (is_leap_year (2024))
print (is_leap_year (1900))




    # if year % 4 == 0:
    #     if year % 100 == 0:
    #     else:
    #         return True
    #         if year % 400 == 0:
    #             return True
    #         else:
    #             return False
    # else:
    #     return False 