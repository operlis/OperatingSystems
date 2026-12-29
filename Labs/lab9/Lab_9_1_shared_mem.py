import multiprocessing

def add(counter_value):
    for _ in range(50000):
        counter_value.value += 1

def sub(counter_value):
    for _ in range(50000):
        counter_value.value -= 1


if __name__ == "__main__":
    # The following will be a shared memory segment between processes
    counter = multiprocessing.Value('i', 0)

    add_process = multiprocessing.Process(target=add, args=[counter])
    sub_process = multiprocessing.Process(target=sub, args=[counter])

    add_process.start()
    sub_process.start()

    add_process.join()
    sub_process.join()

    print(counter.value)