
from builtins import print, sorted
from math import sqrt

num = 36
result = []

for i in range(1, int(sqrt(num)) + 1):
    if num % i == 0:
        result.append(i)

        if i != num // i:
            result.append(num // i)


print(result)
print("result", sorted(result))