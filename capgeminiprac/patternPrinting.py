n = 3
for i in range(n):
    print("*"*(n-i) + "."*(2*i+1) + "*"*(n-i))
for i in range(n-2, -1, -1):
    print("*"*(n-i) + "."*(2*i+1) + "*"*(n-i))