def selection_search(arr):
    for i in range(len(arr) - 1):
        selection = arr[i]
        for j in range(i + 1, len(arr)):
            if arr[j] < selection:
                selection = arr[j]
                arr[j] = arr[i]
                arr[i] = selection
    return arr

l = [5, 2, 7, 4, 9, 0, 1, 4]
print(selection_search(l))


def selection_sort_reverse(arr):
    for i in range(len(arr) - 1):
        selection = arr[i]
        for j in range(i + 1, len(arr)):
            # selection = arr[i]
            if selection < arr[j]:
                temp = selection
                arr[i] = arr[j]
                arr[j] = temp
    return arr

x = [5, 2, 7, 4, 9, 0, 1, 4]
print(selection_sort_reverse(x))

print(list(range(10, 0, -1)))

# Time Complexity Analysis of Selection Sort:
# Best-case: O(n2), best case occurs when the array is already sorted. (where n is the number of integers in an array)
# Average-case: O(n2), the average case arises when the elements of the array are in a disordered or random order, without a clear ascending or descending pattern.
# Worst-case: O(n2), The worst-case scenario arises when we need to sort an array in ascending order, but the array is initially in descending order.