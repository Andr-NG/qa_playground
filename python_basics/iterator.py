from typing import Self


class MyIterator:

    def __init__(self, num: int, start: int = 1) -> None:
        self.num = num
        self.start = start

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> int | None:
        if self.start > self.num:
            raise StopIteration

        current = self.start

        if current <= self.num:
            self.start += 1
            return current


my_iter = MyIterator(5)

for el in my_iter:
    print(el)