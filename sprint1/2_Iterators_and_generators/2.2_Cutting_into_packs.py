from itertools import count, islice

def chunked(iterable, size):
    iterator = iter(iterable)

    while True:
        chunck = tuple(islice(iterator, size))

        if len(chunck) == 0:
            return
        
        yield chunck



assert list(chunked(range(7), 3)) == [(0, 1, 2), (3, 4, 5), (6,)]
assert next(chunked(count(), 2)) == (0, 1)

array = list(range(7))
chunked(array, 3)