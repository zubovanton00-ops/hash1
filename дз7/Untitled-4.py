def simple_hash(s):
    """Возвращает «хеш» строки — сумму ASCII-кодов символов."""
    return sum(ord(ch) for ch in s)

class SimpleMap:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _index(self, key):
        return simple_hash(key) % self.size

    def add(self, key):
        """Добавить строку. Если уже есть — не дублировать."""
        idx = self._index(key)
        bucket = self.table[idx]
        for k, _ in bucket:
            if k == key:
                return  
        bucket.append((key, simple_hash(key)))

    def get(self, key):
        """Найти хеш-значение по ключу. Если не найдено — None."""
        idx = self._index(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None


m = SimpleMap(size=5)

strings = ["abc", "hello", "xyz", "ab", "ba", "test"]
for s in strings:
    m.add(s)

for s in strings:
    print(f"{s!r:10} → {m.get(s)}")

print()
print("Корзина 0:", m.table[0])
print("Корзина 1:", m.table[1])
# …