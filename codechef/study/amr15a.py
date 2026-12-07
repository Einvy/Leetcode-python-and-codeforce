n = int(input())
a = list(map(int,input().split()))
count = 0
for thing in a:
    if thing % 2 == 0:
        count += 1
        
oddcount = n - count
if count > oddcount:
    print("READY FOR BATTLE")
else:
    print("NOT READY")
