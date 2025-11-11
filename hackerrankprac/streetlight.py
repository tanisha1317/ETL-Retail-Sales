def minLights(locations):
    n = len(locations)
    intervals = []

    # Step 1: Build coverage intervals
    for i in range(n):
        left = max(1, i+1 - locations[i])   # +1 for 1-based indexing
        right = min(n, i+1 + locations[i])
        intervals.append((left, right))

    # Step 2: Sort intervals
    intervals.sort(key=lambda x: (x[0], -x[1]))

    # Step 3: Greedy coverage
    res, curr_end, i = 0, 0, 0
    while curr_end < n:
        next_end = curr_end   # reset each round
        while i < len(intervals) and intervals[i][0] <= curr_end + 1:
            next_end = max(next_end, intervals[i][1])
            i += 1

        if next_end == curr_end:  # no progress -> cannot cover road
            return -1

        res += 1
        curr_end = next_end

    return res


# ----------------------------
# Input in HackerRank style
if __name__ == "__main__":
    n = int(input().strip())
    locations = []
    for _ in range(n):
        locations.append(int(input().strip()))
    print(minLights(locations))
