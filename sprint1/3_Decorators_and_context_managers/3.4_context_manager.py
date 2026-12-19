import time
from contextlib import contextmanager

class timer:
    def __init__(self, suppress=False):
        self.suppress = suppress

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        print(f"Прошло времени {elapsed:.6f} сек")
        return self.suppress



@contextmanager
def timer2(suppress=False):
    start = time.perf_counter()
    try:
        yield
    except Exception:
        if not suppress:
            raise
    finally:
        print(f"Время: {time.perf_counter() - start:.6f} сек")


# 1. Печатает время и падает с ZeroDivisionError
with timer(): 1/0

# 2. Печатает время, не падает и выводит print дальше
with timer2(suppress=True):
    1 / 0
print("Следующий блок кода")


"""
    Python передает в __exit__ информацию об ошибке (если она была).
    Если __exit__ возвращает True - Python гасит исключение и выполняет код дальше.
    Если __exit__ возвращает False (или None, т.е. ничего не возвращает) - исключение полетит дальше
"""