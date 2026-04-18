def tub_son(son):
    if son <= 1:
        return False
    for i in range(2, int(son ** 0.5) + 1):
        if son % i == 0:
            return False
    return True

# Test qilish
print(tub_son(11))  # True
print(tub_son(15))  # False
print(tub_son(2))   # True
print(tub_son(1))   # False
print(tub_son(0))   # False
```

```python
def tub_son(son):
    if son <= 1:
        return False
    for i in range(2, int(son ** 0.5) + 1):
        if son % i == 0:
            return False
    return True

# Test qilish
print(tub_son(11))  # True
print(tub_son(15))  # False
print(tub_son(2))   # True
print(tub_son(1))   # False
print(tub_son(0))   # False
