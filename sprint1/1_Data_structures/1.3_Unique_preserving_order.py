from time import perf_counter

def unique(items):
    return list(dict.fromkeys(items))


assert unique([3, 1, 3, 2, 1]) == [3, 1, 2]

# Замер времени выполнения одного вызова
items = list(range(1_000_000)) * 2

start = perf_counter()
result = unique(items)
elapsed = perf_counter() - start

print(f"Время работы: {elapsed:.2f} с")
assert elapsed < 1, f"Функция заняла {elapsed:.3f} с"