def add(a, b):
    return a - b

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

if __name__ == "__main__":
    print("Sum:", add(5, 3))
    print("Factorial of 5:", factorial(5))
