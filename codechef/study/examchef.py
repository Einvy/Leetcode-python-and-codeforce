t = int(input())

for _ in range(t):
    x,y,z = map(int,input().split())
    total = x * y
    if 2 * z > total:
        print("YES")
    else:
        print("NO")
