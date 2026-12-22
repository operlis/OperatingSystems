import multiprocessing
import time
import math

def myFactorial(num):
    if num == 0:
        return 1
    return num * myFactorial(num-1)

class FactorialWorker:
    def __init__(self, num_array):
        self.num_array = num_array

    def run(self):
        for num in self.num_array:
            res = math.factorial(num)
        # print("finished running all numbers.")


if __name__ == "__main__":


    process_count_list = [2**n for n in range(6)] # 1,2,4,8,16,32
    calc_list = [n for n in range(100000, 100050)]



    for num_of_chunks in process_count_list:
        print('*'*20, num_of_chunks, '*'*20)

        processes = []

        # Calculate base chunk size and remainder
        chunk_size = len(calc_list) // num_of_chunks  # 20 // 3 = 6
        remainder = len(calc_list) % num_of_chunks  # 20 % 3 = 2

        # Distribute items fairly:
        #   - First 'remainder' processes get (chunk_size + 1) items
        #   - Remaining processes get chunk_size items

        current_idx = 0
        start = time.perf_counter()
        for i in range(num_of_chunks):

            if i < remainder:
                items_count = chunk_size + 1  # Processes 0,1 get 7 items
            else:
                items_count = chunk_size  # Process 2 gets 6 items

            start_idx = current_idx
            end_idx = current_idx + items_count
            chunk = calc_list[start_idx:end_idx]
            current_idx = end_idx

            worker = FactorialWorker(chunk)

            p = multiprocessing.Process(target=worker.run)
            p.start()
            processes.append(p)

            # some change
            # print(f"Chunk {i}: items[{start_idx}:{end_idx}] = {chunk}")

        for process in processes:
            process.join()

        finish = time.perf_counter()

        print(f'Finished in: {round(finish - start, 2)}')