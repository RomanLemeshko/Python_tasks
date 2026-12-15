import string

# Решение через dict
def top_words(text: str, n: int) -> list[tuple[str, int]]:
    lower_text = text.lower()
    characters = []
    for ch in lower_text:
        if ch in string.punctuation:
            characters.append(' ')
        else:
            characters.append(ch)
    clean_text = ''.join(characters)
    words = clean_text.split()
    word_counts = {}
    for word in words:
        if word_counts.get(word):
           word_counts[word] += 1
        else:
           word_counts[word] = 1

    filtered_word_counts = sorted(word_counts.items(), key = lambda x: x[1], reverse=True)
    return filtered_word_counts[:n]

assert top_words("a b a, c! A b", 2) == [("a", 3), ("b", 2)]

# Сложность по времени = О(n), где n = кол-во слов + О(m log m), где m = кол-во уникальных слов
# Сложность по памяти = О(n), т.к. нужно хранить все элементы до сортировки


# Решение через collections.Counter
from collections import Counter

def top_words2(text: str, n: int) -> list[tuple[str, int]]:
    lower_text = text.lower()
    characters = []
    for ch in lower_text:
        if ch in string.punctuation:
            characters.append(' ')
        else:
            characters.append(ch)
    clean_text = ''.join(characters)
    word_counter: Counter[str] = Counter(clean_text.split())
    char_counter = Counter(word_counter)
    return char_counter.most_common(n)

assert top_words2("a b a, c! A b", 2) == [("a", 3), ("b", 2)]

# Сложность по времени = О(n), где n = кол-во слов + О(m log m), где m = кол-во уникальных слов
# Сложность по памяти = О(n), т.к. нужно хранить все элементы из текста