import threading
import multiprocessing
import time
import math

def cpu_bound_task():
    print("work started")
    for x in range(50_000, 50_100):
        math.factorial(x)
    print("work finished")


def run_in_threads():
    threads = []
    for _ in range(4):
        t = threading.Thread(target=cpu_bound_task)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

def run_in_processes():
    processes = []
    for _ in range(4):
        p = multiprocessing.Process(target=cpu_bound_task)
        processes.append(p)
        p.start()
    for p in processes:
        p.join()

if __name__ == "__main__":
    start = time.perf_counter()
    run_in_threads()
    print("Multithreading time:", time.perf_counter() - start)

    start = time.perf_counter()
    run_in_processes()
    print("Multiprocessing time:", time.perf_counter() - start)
