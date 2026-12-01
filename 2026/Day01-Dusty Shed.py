from collections import Counter as c
from math import prod as p

m = [x[0] for x in c([int(n) for n in open("01.txt").readlines()]).most_common()]
print(p(m[:3]))
print(p(m[-3:]))

