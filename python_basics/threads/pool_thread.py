import time
from concurrent.futures import Future, ThreadPoolExecutor
from typing import List


def worker(num: int) -> int:
    print("Worker is starting...")
    print(f"Calculating square of {num}")
    time.sleep(1)
    print("Calculating over")
    return num**2


def execute() -> list[Future[int]]:
    with ThreadPoolExecutor(max_workers=3) as executor:
        return [executor.submit(worker, i) for i in range(1, 11)]


def mapped_execute() -> List[int]:
    with ThreadPoolExecutor(max_workers=3) as executor:
        return list(executor.map(worker, [i for i in range(1, 11)]))


def main() -> None:
    print("Main thread is starting...")

    # print([ft.result() for ft in execute()])
    print(mapped_execute())

    print("Main thread done")


if __name__ == "__main__":
    main()
