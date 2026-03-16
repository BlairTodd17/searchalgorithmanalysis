from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search
import random

arr = [random.randint(1, 100) for _ in range(20)]
arr.sort()

target = random.choice(arr) if random.random() < 0.5 else 999

print("Array:", arr)
print("Target:", target)

index = recursive_binary_search(arr, target, 0, len(arr) - 1)
print("Recursive Binary Search:", index)

index = iterative_binary_search(arr, target)
print("Iterative Binary Search:", index)

index = sequential_search(arr, target)
print("Sequential Search:", index)