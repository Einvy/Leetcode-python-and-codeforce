t = int(input())

for _ in range(t):
    b = list(map(int,input().split()))
    if b.count(0) >= 2:
        print("Water filling time")
    else:
        print("Not now")
