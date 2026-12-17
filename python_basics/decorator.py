import time
from functools import wraps
from typing import Callable


def log_time(func) -> Callable[..., None]:
    print("Inside decorator")

    def wrapper(*args, **kwargs) -> None:
        print("Inside wrapper/original func")
        start: float = time.perf_counter()
        func(*args, **kwargs)
        end: float = time.perf_counter()
        print(f"Elapsed time: {end - start:.5f} seconds")

    return wrapper


@log_time
def iterate_over_list(num: int) -> None:
    print("Inside iterating function")
    for el in range(1, num):
        print(el)
    print("End of iterating")


def measure_time(func):
    @wraps(func) # to preserve the original function's metadata when decorating it.
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        res = func(*args, **kwargs)
        end = time.perf_counter()
        elapsed = end - start
        print(f"Exectuion time: {elapsed:.1f}")
        return res

    return wrapper


@measure_time
def calculate(a, b):
    time.sleep(0.2)
    return a + b


result = calculate(10, 20)
print(result)