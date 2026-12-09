total = 0
for _ in range(int(input())):
    n = int(input())
    total = int(n * 50)
    print(int(total - (total * 0.70)))
