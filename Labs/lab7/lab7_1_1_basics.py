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

    p1 = multiprocessing.Process(target=run_task)
    p2 = multiprocessing.Process(target=run_task)

    start = time.perf_counter()

    p1.start()
    p2.start()

    # the join() method orders to wait for the child process execution
    p1.join()
    p2.join()

    finish = time.perf_counter()

    print(f'Finished in: {finish-start}')