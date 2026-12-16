class CountdownIterator:
    def __init__(self, n):
        self.current = n

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        else:
            num = self.current
            self.current -= 1
            return num
        
iterator = CountdownIterator(3)
print(list(iterator)) # [3, 2, 1]
print(list(iterator)) # []


class Countdown:
    def __init__(self, n):
        self.current = n

    def __iter__(self):
        c = CountdownIterator(self.current)
        return c
        
c = Countdown(3)
print(list(c)) # [3, 2, 1]
print(list(c)) # [3, 2, 1]