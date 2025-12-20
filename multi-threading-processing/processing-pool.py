from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import os

def square_number(n):
    print(f"Process {os.getpid()} is squaring {n}")
    time.sleep(1)
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]

    # Create a pool of worker processes
    with ProcessPoolExecutor(max_workers=3) as executor:
        # Submit all tasks
        futures = [executor.submit(square_number, n) for n in numbers]

        # Collect results as they complete
        for future in as_completed(futures):
            print("Result:", future.result())

    print("All processes completed.")
