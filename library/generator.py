import hashlib
import random


def generate_text(book_hash: str, pages: int = 20, lines_per_page: int = 40):
    seed = int(hashlib.md5(book_hash.encode()).hexdigest(), 16) % (2 ** 32)
    rng = random.Random(seed)

    alphabet = 'abcdefghijklmnopqrstuvwxyz ,.?!;:()'
    pages_content = []

    for page_num in range(1, pages + 1):
        page_lines = []
        for _ in range(lines_per_page):
            length = rng.randint(40, 80)
            line = ''.join(rng.choice(alphabet) for _ in range(length))
            line = line.capitalize()
            if line[-1] not in '.!?':
                line += '.'
            page_lines.append(line)
        pages_content.append(page_lines)
    return pages_content


def get_book_info(book_hash: str):
    rng = random.Random(hashlib.md5(book_hash.encode()).hexdigest())
    titles = [
        "Книга Песчинок", "Трактат о Лабиринтах", "Зеркало и Эхо",
        "Бесконечная Полка", "Шёпот Шестигранников", "Кодекс Случая"
    ]
    authors = ["Борхес", "Аноним", "Библиотекарь", "Hex-Мастер"]
    return {
        "title": rng.choice(titles) + " " + book_hash[:4],
        "author": rng.choice(authors),
        "year": rng.randint(1, 10000),
        "shelf": book_hash[0] + book_hash[-1]
    }