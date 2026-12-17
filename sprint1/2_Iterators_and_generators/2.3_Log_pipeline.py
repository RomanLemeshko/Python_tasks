import tracemalloc
from pathlib import Path

def create_log():
    with open("practice.log", "x", encoding="utf-8") as log:
        for i in range(2_000_000):
            level = "ERROR" if (i + 1) % 10 == 0 else "INFO"
            user = i % 103

            line = f"2026-01-01 12:00:00 {level} user={user}\n"
            log.write(line)


def read_lines(path):
    with open(path, "r", encoding="utf8") as log:
        for line in log:
            yield line


def read_errors(lines):
        for line in lines:
            if "ERROR" in line:
                yield line


def get_users(errors):
        for line in errors:
            yield line.split()[-1]

def count_erros_user(users):
    result = {}
    for user in users:
        result[user] = result.get(user, 0) + 1
    
    return result


create_log()


def with_generators(file):
    lines = read_lines(file)
    errors = read_errors(lines)
    users = get_users(errors)
    return count_erros_user(users)


def with_lists(file):
    with open(file, encoding="utf-8") as log:
        lines = log.readlines()
        errors = list(read_errors(lines))
        users = list(get_users(errors))
        return count_erros_user(users)


def measure_peak(func, file):
    tracemalloc.start()
    try:
        result = func(file)
        current, peak = tracemalloc.get_traced_memory()
        return result, peak      
    finally:
        tracemalloc.stop()
     
generator_result, generator_peak = measure_peak(with_generators, "practice.log")
list_result, list_peak = measure_peak(with_lists, "practice.log")
file_size = Path("practice.log").stat().st_size

print(f"Размер файла: {file_size}")
print(f"Пик с генераторами: {generator_peak}")
print(f"Пик со списками: {list_peak}")
print(f"Отношение размера файла к пику с генераторами: {generator_peak / file_size}")
print(f"Отношение размера файла к пику со списками: {list_peak / file_size}")