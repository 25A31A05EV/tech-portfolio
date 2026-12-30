def majority_element(arr):
    freq = {}

    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    for num, count in freq.items():
        if count > len(arr) // 2:
            return num

    return None


print(majority_element([2, 2, 1, 2, 3, 2, 2]))
print(majority_element([1, 1, 2, 2, 2]))
print(majority_element([1, 2, 3]))