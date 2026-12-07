t = int(input())
buy = 0
for _ in range(t):
    x,y = map(int,input().split())
    buy = (x*y) / 100
    print(int(buy))
# Could also do print((x*y) // 100)
# The // converts it into an integer.
