import threading
import time


def worker(name: str, stop_event: threading.Event) -> None:
    try:
        while not stop_event.is_set():
            print(f"Running worker {name}...")
            time.sleep(1)
    finally:
        print(f"Worker {name} got shutdown signal")
        print(f"Worker {name} running teardown ...")


def main() -> None:
    print("Main thread starts")
    stop_event = threading.Event()

    thread = threading.Thread(
        target=worker,
        args=(
            "Boom",
            stop_event,
        ),
    )
    thread.start()

    # try-finally block guarantees that the shutdown signal is sent and the child thread executes the teardown logic properly
    try:
        deadline: float = time.monotonic() + 5
        while time.monotonic() < deadline:
            print("Main thread is doing work here")
            time.sleep(0.5)
        print("Main thread finishes work")
    finally:
        print("Main thread sends shutdown signal")
        stop_event.set()

        print("Main thread waits for Worker thread to finish")
        thread.join()
        print("Worker thread finished")


if __name__ == "__main__":
    main()
