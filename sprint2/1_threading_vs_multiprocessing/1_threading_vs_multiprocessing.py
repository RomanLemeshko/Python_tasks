import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

RUNS = 8
WORKERS = 4


def cpu_task(n: int = 5_000_000) -> int:
    return sum(i * i for i in range(n))


def io_task(delay: float = 0.5) -> float:
    time.sleep(delay) # имитация ожидания сети или диска
    return delay


def measurement(func, pools):
    start = time.perf_counter()

    expected = [func() for _ in range(RUNS)]

    elapsed = time.perf_counter() - start
    print(f"{func.__name__} Последовательный вызов: {elapsed:.4f} сек.")

    for pool in pools:
        start = time.perf_counter()

        with pool(max_workers=WORKERS) as executor:
            futures = [executor.submit(func) for _ in range(RUNS)]
            results = [future.result() for future in futures]

        elapsed = time.perf_counter() - start

        assert results == expected
        
        print(f"{func.__name__} {pool.__name__}: {elapsed:.4f} сек.")

if __name__ == "__main__":
    pools = (ProcessPoolExecutor, ThreadPoolExecutor)
    measurement(cpu_task, pools)
    measurement(io_task, pools)