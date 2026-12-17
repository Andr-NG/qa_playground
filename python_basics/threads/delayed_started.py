import threading
import time


def worker(start: threading.Event) -> None:
    print("Worker threads waits for main thread to send start signal")
    start.wait()
    print("Worker received start signal")
    deadline = time.monotonic() + 5

    try:
        while not start.is_set():
            while time.monotonic() <= deadline:
                print("Worker running")
                time.sleep(1)

    finally:
        print("Worker got shutdown signal")
        print("Worker running teardown ...")


def main() -> None:
    start_event = threading.Event()
    deadline = time.monotonic() + 5
    t = threading.Thread(target=worker, args=(start_event,))
    t.start()

    try:
        while time.monotonic() <= deadline:
            print("Main thread is doing work")
            time.sleep(1)

        print("Main thread sends start signal")
        start_event.set()
        start_event.clear()

        for _ in range(5):
            print("Main thread keeps working")
            time.sleep(1)

    finally:
        print("Main thread sends shutdown signal")
        start_event.set()

        t.join()
        print("Worker thread done")


if __name__ == "__main__":
    main()
