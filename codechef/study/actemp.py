t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    if max(a, c) <= b: # or a <= b and c <= b:
        print("Yes")
    else:
        print("No")
