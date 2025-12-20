from concurrent.futures import ThreadPoolExecutor
import time

def print_number(n):
    print(f"Printing number: {n}")
    time.sleep(1)
    return f"Done {n}"

# Create a pool with 3 threads
with ThreadPoolExecutor(max_workers=3) as executor:
    numbers = [1, 2, 3, 4, 5]

    # Submit all tasks to the thread pool
    results = executor.map(print_number, numbers)

    # Print results as they complete
    for result in results:
        print(result)

print("All tasks completed.")
