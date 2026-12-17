import threading
import time


def worker() -> None:
    print("Worker started...")
    time.sleep(10)


def main() -> None:
    print("Starting main thread")

    thread = threading.Thread(target=worker)
    thread.start()

    # without join(), non-daemon threads keep running till they finish

    print("Main thread finished")


if __name__ == "__main__":
    main()
