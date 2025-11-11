import bisect

def maximizeEarnings(jobs):
    n = len(jobs)
    #Sort by end time
    jobs.sort(key=lambda x: x[1])

    #Extract start times and end times for binary search
    start_times = [job[0] for job in jobs]
    end_times = [job[1] for job in jobs]
    profits = [job[2] for job in jobs]

    # dp[i] = max profit using first i jobs
    dp = [0] * (n+1)

    for i in range(1, n+1):
        # Option 1: skip this job
        option1 = dp[i-1]

        # Option 2: take this job
        idx = bisect.bisect_right(end_times, jobs[i-1][0]) - 1
        option2 = profits[i-1] + (dp[idx+1] if idx >= 0 else 0)

        dp[i] = max(option1, option2)

    max_profit = dp[n]

    total_jobs = len(jobs)
    total_profit = sum(p for _, _, p in jobs)

    # Now, how many jobs Anirudh picked?
    # We can backtrack to count chosen jobs

    chosen_jobs=[]
    i = n
    while i > 0:
        if dp[i] != dp[i-1]:
            chosen_jobs.append(jobs[i-1])
            idx = bisect.bisect_right(end_times, jobs[i-1][0]) - 1
            i = idx + 1
        else:
            i -= 1

    jobs_taken = len(chosen_jobs)

    return total_jobs - jobs_taken, total_profit - max_profit

#---------------------
#input

if __name__ == "__main__":
    n = int(input().strip())
    jobs = []
    for _ in range(n):
        start = int(input().strip())
        end = int(input().strip())
        profit = int(input().strip())
        jobs.append((start, end, profit))

    result = maximizeEarnings(jobs)
    print(result[0])
    print(result[1])