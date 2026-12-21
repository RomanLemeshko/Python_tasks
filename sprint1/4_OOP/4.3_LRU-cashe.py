from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cashe: OrderedDict[int, int] = OrderedDict()
        

    def get(self, key: int) -> int:
        if key not in self.cashe:
            return -1
        
        self.cashe.move_to_end(key)
        return self.cashe[key]
        

    def put(self, key: int, value: int) -> None:
        self.cashe[key] = value
        self.cashe.move_to_end(key)

        if len(self.cashe) > self.capacity:
            self.cashe.popitem(False)