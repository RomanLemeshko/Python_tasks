import threading
import time

THREADS = 8
INCREMENTS = 1_000
EXPECTED = THREADS * INCREMENTS

counter = 0
lock = threading.Lock()


def work(n: int) -> None:
    global counter
    for _ in range(n):
        current = counter
        time.sleep(0)  # отдаём управление другому потоку
        counter = current + 1


def work_locked(n: int) -> None:
    global counter
    for _ in range(n):
        with lock:
            current = counter
            time.sleep(0)  # отдаём управление другому потоку
            counter = current + 1


def runner(func) -> int:
    global counter
    counter = 0

    threads = [threading.Thread(target=func, args=(INCREMENTS,)) for _ in range(THREADS)]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    return counter



if __name__ == "__main__":
    print(f"Без замка: {runner(work)}") # Без замка: ~ 1000

    for i in range(10):
        result = runner(work_locked)
        print(f"С замком, запуск {i + 1}: {result}") # С замком: 8000

        assert result == EXPECTED