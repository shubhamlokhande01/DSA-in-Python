import random

def analyze_numbers():
    numbers = [random.randint(1, 100) for _ in range(10)]

    print("Random Numbers:", numbers)
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
    print("Average:", sum(numbers) / len(numbers))
    print("Even Numbers:", [n for n in numbers if n % 2 == 0])
    print("Odd Numbers:", [n for n in numbers if n % 2 != 0])

if __name__ == "__main__":
    analyze_numbers()