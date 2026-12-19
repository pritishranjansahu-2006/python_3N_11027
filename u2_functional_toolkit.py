# Name: <Your Name> | Roll No: <Your Roll No> | Unit 2 | Q2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0  # global counter


def count_op():
    global operations
    operations += 1


def fib(n):
    count_op()
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def factorial(n):
    count_op()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    count_op()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, key, low, high):
    count_op()
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    if lst[mid] < key:
        return binary_search(lst, key, mid + 1, high)
    return binary_search(lst, key, low, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    count_op()
    local_msg = f"{greeting}, {name}{punctuation}"  # local scope
    return local_msg


def read_list():
    return [int(x) for x in input("Enter numbers separated by spaces: ").split()]


while True:
    print("\n1. Recursion  2. Arguments & Scope  3. Lambda Pipeline  4. Exit")
    choice = input("Choice: ")
    if choice == "1":
        n = int(input("Enter n (small, e.g. 8): "))
        print("Fibonacci:", [fib(i) for i in range(n)])
        print("Factorial:", factorial(n))
        lst = sorted(read_list())
        print("Recursive sum:", list_sum(lst))
        key = int(input("Search key: "))
        idx = binary_search(lst, key, 0, len(lst) - 1)
        print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "")
    elif choice == "2":
        print(greet("Asha"))
        print(greet("Asha", "Namaste"))
        print(greet(name="Asha", punctuation="..."))
        print("Total operations so far (global):", operations)
    elif choice == "3":
        data = read_list()
        positives = list(filter(lambda x: x >= 0, data))
        evens = list(filter(lambda x: x % 2 == 0, positives))
        squared = list(map(lambda x: x ** 2, positives))
        discounted = list(map(lambda x: round(x * 0.9, 2), positives))
        print("After removing negatives:", positives)
        print("Evens:", evens)
        print("Squared:", squared)
        print("10% discounted:", discounted)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
