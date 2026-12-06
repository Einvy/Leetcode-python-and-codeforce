n = int(input())
a = []
count = 0
counttwo = 0
for _ in range(n):
    s = input()
    a.append(s)
val = a[0]
valtwo = ""
for things in a:
    if things == val:
        count += 1
    else:
        valtwo = things
        counttwo += 1
if count > counttwo:
    print(val)
else:
    print(valtwo)






