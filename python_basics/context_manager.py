class FileHandler:
    def __init__(self, file_path: str, mode: str) -> None:
        self.file_path = file_path
        self.mode = mode
        self.content = None

    def __enter__(self):
        self.content = open(self.file_path, self.mode)
        return self.content

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.content.close()
        return False


# with FileHandler("file_1.txt", "r") as file:
#     content = file.read()
#     print(content)


a = [1, 2, 3, 4, 5]
b = [6, 7, 8, 9, 7, 8]
c = []

min_len = min(len(a), len(b))
max_len = max(len(a), len(b))
diff = max_len - min_len

for el in range(min_len):
    c.append(a[el])
    c.append(b[el])

if len(b) > len(a):
    c.extend(b[min_len:])

print(c)

