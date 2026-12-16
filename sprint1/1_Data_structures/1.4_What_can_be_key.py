# a = {[1, 2]: "x"} # cannot use 'list' as a dict key (unhashable type: 'list')
# b = {(1, [2]): "x"} # cannot use 'tuple' as a dict key (unhashable type: 'list')

from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class Point:
    x: int
    y: int

point_1 = Point(1, 2)
point_2 = Point(1, 2)

assert point_1 == point_2
assert hash(point_1) == hash(point_2)
assert len({point_1, point_2}) == 1

try:
    point_1.x = 5 # Cannot assign to attribute "x" for class "Point" Attribute "x" is read-only
except FrozenInstanceError as error:
    print(type(error).__name__) # FrozenInstanceError