import random

od = int(input())
do = int(input())
n = int(input())
s = 0
while n > 0:
    r = random.randint(od, do)
    s += r
    n -= 1
print(s)