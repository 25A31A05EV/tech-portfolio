def second_largest(arr):
    largest = None
    second = None

    for num in arr:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    return second


print(second_largest([10, 5, 20, 8, 20]))
print(second_largest([4, 4, 3, 2]))
print(second_largest([5, 5, 5]))