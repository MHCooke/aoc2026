from collections import Counter
from math import prod

with open("input.txt") as f:
  print(prod(list(zip(*Counter(map(int, f.readlines())).most_common(3)))[0]))

with open("input.txt") as f:
  print(prod(list(zip(*Counter(map(int, f.readlines())).most_common()[-3:]))[0]))