def add_tag(tag, tags=[]):
    tags.append(tag)
    print(tags)
    return tags

add_tag("a") # ['a']
add_tag("b") # ['a', 'b']


def add_tag2(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    print(tags)
    return tags

add_tag2("a") # ['a']
add_tag2("b") # ['b']