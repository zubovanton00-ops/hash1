def simple_hash(s):
    """Возвращает «хеш» строки — сумму ASCII-кодов символов."""
    return sum(ord(ch) for ch in s)

print(simple_hash("abc"))   
print(simple_hash(""))      
print(simple_hash("A"))     
print(simple_hash("Hi"))   