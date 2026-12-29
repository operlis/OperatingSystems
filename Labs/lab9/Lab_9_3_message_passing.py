import multiprocessing
import time


def add(queue):
    for _ in range(5000):
        number = queue.get()
        queue.put(number+1)

def sub(queue):
    for _ in range(5000):
        number = queue.get()
        queue.put(number-1)

if __name__ == "__main__":
    # The following queue will be a used for message passing IPC
    queue = multiprocessing.Queue()
    # we can set the queue size by using the argument maxsize=X)
    # Initialize the queue to contain the number 0
    queue.put(0)
    
    add_process = multiprocessing.Process(target=add, args=[queue])
    sub_process = multiprocessing.Process(target=sub, args=[queue])

    start_time = time.perf_counter()

    add_process.start()
    sub_process.start()

    add_process.join()
    sub_process.join()

    print(f"Total execution time: {time.perf_counter() - start_time}")
    print(queue.get())