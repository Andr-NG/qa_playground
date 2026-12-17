import random
import threading
import time


def worker(name: str, id: int) -> None:
    diff = random.randrange(1, 10)
    print(f"Starting worker {name}-{id} with working time {diff}...")
    time.sleep(diff)
    print(f"Finishing worker {name}-{id}...")


def main() -> None:
    threads = []
    print("Starting main thread...")

    for i in range(10):
        thread = threading.Thread(target=worker, kwargs={"name": "Thread", "id": i})
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("Main thread finished")


if __name__ == "__main__":
    main()
