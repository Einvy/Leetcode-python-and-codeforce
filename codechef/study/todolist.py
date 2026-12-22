t = int(input())
for _ in range(t):
    n = int(input())
    vals = list(map(int,input().split()))
    count = 0
    for things in vals:
        if things >= 1000:
            count += 1
    print(count)
