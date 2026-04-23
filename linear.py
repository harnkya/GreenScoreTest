def sum_array(arr):
    total = 0
    for x in arr:
        total += x
    return total


def find_element(arr, target):
    for x in arr:
        if x == target:
            return True
    return False