import multiprocessing
import time

def add(counter_value, lock):
    for _ in range(50000):
        lock.acquire()
        # Critical section
        counter_value.value += 1
        lock.release()

def sub(counter_value, lock):
    for _ in range(50000):
        lock.acquire()
        # Critical section
        counter_value.value -= 1
        lock.release()


if __name__ == "__main__":
    # The following will be a shared memory segment between processes
    counter = multiprocessing.Value('i', 0)
    
    # This lock will be used to synchronize between processes
    lock = multiprocessing.Lock()
    
    add_process = multiprocessing.Process(target=add, args=[counter, lock])
    sub_process = multiprocessing.Process(target=sub, args=[counter, lock])

    start_time = time.perf_counter()

    add_process.start()
    sub_process.start()

    add_process.join()
    sub_process.join()

    print(f"Total execution time: {time.perf_counter() - start_time}")
    print(counter.value)