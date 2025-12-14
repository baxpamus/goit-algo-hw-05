def binary_search_upper_bound(arr, x):
    low, high = 0, len(arr) - 1
    iterations = 0
    upper = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if arr[mid] >= x:
            upper = arr[mid]
            high = mid - 1
        else:
            low = mid + 1

    return iterations, upper