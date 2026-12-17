import queue
import threading
import time


def producer(queue: queue.Queue) -> None:
    print("Producer starts")
    for i in range(1, 11):
        queue.put(f"Task-{i}")
        print(f"Task-{i} produced")
        time.sleep(1)

    queue.put(None)
    print("Producer finished")


def consumer(queue: queue.Queue) -> None:
    print("Producer starts")
    while True:
        task = queue.get()

        if task is None:
            print("No task to process")
            return

        print(f"Processing: {task}")
        time.sleep(3)


def main() -> None:
    print("Main thread starts")
    q = queue.Queue()

    producer_thread = threading.Thread(target=producer, args=(q,))
    consumer_thread = threading.Thread(target=consumer, args=(q,))

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()
    consumer_thread.join()

    print("All tasks completed")


if __name__ == "__main__":
    main()
