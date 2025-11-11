def printTrapezium(N):
    size = 2 * N - 1
    for i in range(1, size+1):
        if i == N:
            # Middle row = all dots
            print("." * size)
        else:
            # Distance form center row
            k = abs(N-i)
            line = ""
            for j in range(size):
                if j == k or j == size - k - 1:
                    line += "*"
                else:
                    line += "."
            print(line)

        
        # Example run
        N = int(input().strip())
        printTrapezium(N)
