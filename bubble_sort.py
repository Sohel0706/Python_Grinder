def bubble_sort(arr):
    for i in range(len(arr) - 1, 0, -1):
        for j in range(i):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr

l = [5, 2, 7, 4, 9, 0, 1, 4]
print(bubble_sort(l))


def bubble_sort_reverse(arr):
    for i in range(len(arr) - 1, 0, -1):
        for j in range(i):
            if arr[j + 1] > arr[j]:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp

    return arr

x = [5, 2, 7, 4, 9, 0, 1, 4]
print(bubble_sort_reverse(x))

# Time Complexity:
# Worst Case: O(n^2)
# This occurs when the array is sorted in reverse order, requiring the maximum number of comparisons and swaps. In each pass, elements "bubble up" to their correct positions, and this process needs to be repeated for roughly n passes, with each pass involving roughly n comparisons.
# Average Case: O(n^2)
# For a randomly ordered array, the number of comparisons and swaps is still proportional to n^2.
# Best Case: O(n)
# This applies to an optimized version of bubble sort that includes a flag to detect if any swaps occurred in a pass. If no swaps occur, it means the array is already sorted, and the algorithm can terminate early after just one pass (which involves n-1 comparisons). For a standard bubble sort without this optimization, the best case remains O(n^2).