import os
import multiprocessing

def child_process(parent_pid):
    print(f"Hi! I'm a child process {os.getpid()} of process id: {parent_pid}", flush=True)
    # The child imported this file again under another name, usually __mp_main__,
    # so the "if __name__ == '__main__'" block below does not run in the child.
    print(__name__, flush=True)

if __name__ == "__main__":
    pid = os.getpid()
    print(f"Hi! I'm process {pid}")
    print(__name__)

    # Here we create a new instance of the Process class and assign our
    # `child_process` function to be executed.
    process = multiprocessing.Process(target=child_process, args=[pid])

    # We then start the process
    process.start()

    # And finally, we join the process. This will make our script to hang and
    # wait until the child process is done.
    process.join()
    print('Parent process done')