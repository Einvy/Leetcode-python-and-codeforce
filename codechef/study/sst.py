t = int(input())

for _ in range(t):
    a,b = map(int,input().split())
    reala = a * 2
    realb = b 
    
    if reala > realb:
        print("FIRST")
    elif reala < realb:
        print("SECOND")
    else:
        print("ANY")
