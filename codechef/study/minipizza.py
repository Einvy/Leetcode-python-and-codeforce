t = int(input())
slice = 4

for _ in range(t):
    n,x = map(int,input().split())
    total = n * x 
    if total % int(slice) == 0:
        print(total // int(slice))
    else:
        print((total // int(slice) + 1))
