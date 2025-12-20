import threading  # Import threading module to create and manage threads
import time       # Import time module to use sleep() and measure execution time

# Function to print numbers from 1 to 5 with a delay
def print_numbers():
    for i in range(1, 6):
        print(i)
        time.sleep(1)  # Pause for 1 second between each number

# Function to print letters A to E with a delay
def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(letter)
        time.sleep(1)  # Pause for 1 second between each letter

# Create two threads — one for numbers and one for letters
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Record the start time
t = time.time()

# Start both threads (they will run concurrently)
t1.start()
t2.start()

# Wait for both threads to complete (main thread pauses until both finish)
t1.join()
t2.join()

# Calculate total time taken
t_end = time.time() - t

# Print completion message and total execution time
print("Finished printing numbers and letters.")
print(f"Time taken: {t_end:.2f} seconds")
