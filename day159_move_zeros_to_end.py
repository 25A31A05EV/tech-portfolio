def move_zeros(arr):
    result = []

    for num in arr:
        if num != 0:
            result.append(num)

    zeros = len(arr) - len(result)

    result.extend([0] * zeros)

    return result


print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([0, 0, 1]))
print(move_zeros([1, 2, 3]))