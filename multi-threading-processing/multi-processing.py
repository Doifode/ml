import multiprocessing  # Import multiprocessing module to run tasks in parallel using multiple CPU cores
import time             # Import time module to use sleep() and measure execution time

# Function to print numbers from 1 to 5
def print_numbers():
    for i in range(1, 6):
        print(i)
        time.sleep(1)  # Simulate some work by pausing for 1 second between prints

# Function to print letters A to E
def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(letter)
        time.sleep(1)  # Simulate some work by pausing for 1 second between prints

if __name__ == "__main__":
    # Measure the start time
    start_time = time.time()
     # Create two separate processes for parallel execution
    p1 = multiprocessing.Process(target=print_numbers)
    p2 = multiprocessing.Process(target=print_letters)

    # Start both processes
    p1.start()
    p2.start()

    # Wait until both processes finish execution
    p1.join()
    p2.join()

    # Calculate total time taken
    end_time = time.time() - start_time

    # Print results
    print("Finished printing numbers and letters using multiprocessing.")
    print(f"Time taken: {end_time:.2f} seconds")
