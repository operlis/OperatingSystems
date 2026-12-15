import multiprocessing
import time

def run_task():
    print('Sleeping 1 second')
    time.sleep(1)
    print('Done sleeping')


if __name__ == "__main__":
    # The child process starts a fresh Python that imports this file again
    # (always on Windows and macOS, and by default on Linux since Python 3.14).
    # This "if" stops the child from creating processes all over again.

    processes = []

    start = time.perf_counter()

    for _ in range(10):
        p = multiprocessing.Process(target=run_task)
        p.start()
        processes.append(p)

    for process in processes:
        process.join()

    finish = time.perf_counter()

    print(f'Finished in: {round(finish - start, 2)}')
    # Sleeping processes wait without using the CPU (Waiting state, Lecture 4),
    # so 10 of them finish in about 1 second, not 10.
          