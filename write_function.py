# Version I came up with
def is_leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

print(is_leap(2400))

# Cleaner version
def is_leap_bool(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

print(is_leap_bool(2400))