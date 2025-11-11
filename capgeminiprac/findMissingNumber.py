def findMissingNumber(arr, n):
    total = n * (n+1) // 2
    return total - sum(arr)

print(findMissingNumber([1,2,3,5,6], 6))
