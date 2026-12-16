FIRST_BAD = 4  # the tests change this


def is_bad_version(version):
    # Given: True if this version is bad.
    return version >= FIRST_BAD


def first_bad_version(n):
    low, high = 1, n
    while low < high:
        mid = (low + high) // 2
        if is_bad_version(mid):
            high = mid
        else:
            low = mid + 1
    return low


print(first_bad_version(5))
