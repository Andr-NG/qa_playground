import threading
import time


def worker(name: str) -> None:
    print(f"Worker {name} started")
    time.sleep(5)
    print(f"Worker {name} done")


def main() -> None:
    print("Main thread started")

    thread1 = threading.Thread(target=worker, args=("Thread-1",))
    thread2 = threading.Thread(target=worker, args=("Thread-2",))

    print("Starting threads...")
    thread1.start()
    thread2.start()

    thread1.join()
    print("Finishing Thread-1")

    thread2.join()
    print("Finishing Thread-2")

    print("All threads finished")


if __name__ == "__main__":
    main()
