from django.shortcuts import render
from django.http import Http404
from .generator import generate_text, get_book_info


def book_detail(request, book_hash):
    if not book_hash.isalnum() or len(book_hash) < 4:
        raise Http404("Некорректный адрес книги")

    try:
        page = int(request.GET.get('page', 1))
    except ValueError:
        page = 1

    pages_content = generate_text(book_hash, pages=50, lines_per_page=30)

    if page < 1 or page > len(pages_content):
        raise Http404("Страница не найдена")

    book_info = get_book_info(book_hash)

    current_page_text = pages_content[page - 1]

    context = {
        'book_hash': book_hash,
        'title': book_info['title'],
        'author': book_info['author'],
        'year': book_info['year'],
        'shelf': book_info['shelf'],
        'page': page,
        'total_pages': len(pages_content),
        'page_lines': current_page_text,
    }
    return render(request, 'library/book_detail.html', context)


def random_book(request):
    import random, string
    random_hash = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    from django.shortcuts import redirect
    return redirect('library:book_detail', book_hash=random_hash)

def home_redirect(request):
    from django.shortcuts import redirect
    return redirect('library:random_book')