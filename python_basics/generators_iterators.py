itr = (i for i in range(3))
# print(next(itr))
# print(next(itr))
# print(next(itr))

# # raises StopIteration because it can interated over only once
# print(next(itr))


def batch_generator(items, batch_size):
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    iterator = iter(items)

    while True:
        batch = []

        for _ in range(batch_size):
            try:
                batch.append(next(iterator))
            except StopIteration:
                break

        if not batch:
            return

        yield batch


print(list(batch_generator([1, 2, 3, 4, 5], 2)))