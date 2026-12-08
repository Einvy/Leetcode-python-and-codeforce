for _ in range(int(input())):
    ref = list(map(int,input().split()))
    if sum(ref) == 0:
        print("IN")
    else:
        print("OUT")
