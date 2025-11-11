def secondLargestElement(arr):
    unique = list(set(arr))
    unique.sort()
    return unique[-2]

print(secondLargestElement([7, 4, 9, 2, 11]))