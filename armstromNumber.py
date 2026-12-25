n = 153
num = n
total = 0
while num > 0:
    digit = num % 10
    total += digit ** 3
    num //= 10

if total == n:
    print(f"{n} is an Armstrong number.")
else:
    print(f"{n} is not an Armstrong number.")