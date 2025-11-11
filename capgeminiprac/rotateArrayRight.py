def rotate_right(arr, k):
    k = k % len(arr)
    return arr[-k:] + arr[:-k]
print(rotate_right([10, 20, 30,40, 50], 3))