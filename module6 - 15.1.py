from datetime import datetime
import multiprocessing
import random
import time


def print_time():
    # Wait a random number of seconds between 0 and 1
    time.sleep(random.random())
    # Print the current time
    print(f"Current Time: {datetime.now().strftime('%H:%M:%S.%f')}")


if __name__ == "__main__":
    # Create and start three separate processes
    processes = []
    for _ in range(3):
        p = multiprocessing.Process(target=print_time)
        processes.append(p)
        p.start()

    # Ensure all processes finish before the script ends
    for p in processes:
        p.join()
