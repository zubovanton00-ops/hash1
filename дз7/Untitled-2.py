class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:         
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def search(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True
        return False

    def resize(self):
        """Увеличивает размер вдвое и перераспределяет элементы."""
        old_table = self.table
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        for bucket in old_table:
            for key, value in bucket:
                self.insert(key, value)  


ht = HashTable(size=5)

for i in range(10):
    ht.insert(f"key{i}", i)

print("До resize (размер =", ht.size, ")")
print(ht.table)

ht.resize()

print("\nПосле resize (размер =", ht.size, ")")
print(ht.table)

all_ok = True
for i in range(10):
    if ht.search(f"key{i}") != i:
        all_ok = False
        print(f"Ошибка: не найдено key{i}")

print("\nВсе 10 элементов на месте?", all_ok)