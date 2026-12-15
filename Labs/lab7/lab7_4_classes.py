import multiprocessing
import time

class TaskRunner:
    def __init__(self, duration):
        self.duration = duration

    def run_task(self):
        print(f"Sleeping for {self.duration} seconds.")
        time.sleep(self.duration)
        print(f"Done sleeping.")

if __name__ == "__main__":
    task1 = TaskRunner(2)
    task2 = TaskRunner(3)

    start = time.perf_counter()

    process1 = multiprocessing.Process(target=task1.run_task)
    process2 = multiprocessing.Process(target=task2.run_task)

    process1.start()
    process2.start()

    process1.join()
    process2.join()

    finish = time.perf_counter()
    # Both tasks run at the same time: about 3 seconds in total, not 2 + 3 = 5
    print(f"All tasks completed in {round(finish - start, 2)} seconds.")
