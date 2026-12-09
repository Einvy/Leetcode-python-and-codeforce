for _ in range(int(input())):
    n,x = map(int,input().split())
    if n <= x:
        print(0)
    else:
        required = n - x
        total = (required + 3) // 4
        print(total)
