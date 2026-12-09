pages = 0
notebook = 0
for _ in range(int(input())):
    n = int(input())
    pages = 1000 * n
    notebook = pages / 100
    print(int(notebook))
