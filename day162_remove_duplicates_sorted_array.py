def remove_duplicates(arr):
    result = []

    for num in arr:
        if not result or num != result[-1]:
            result.append(num)

    return result


print(remove_duplicates([1, 1, 2, 2, 3, 4, 4]))
print(remove_duplicates([5, 5, 5, 5]))
print(remove_duplicates([1, 2, 3, 4]))