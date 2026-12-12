from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Book, Address,Student, Publisher, Author
from django.db.models import Q, Count, Sum, Avg, Max, Min
from django.utils import timezone
from .forms import BookForm

def index(request):
    name = request.GET.get("name") or "world!"  
    return render(request, "bookmodule/index.html", {"name": name})      

def index2(request, val1=0): 
    return HttpResponse("value1 = " + str(val1))

##def viewbook(request, bookId):
    # assume that we have the following books somewhere (e.g. database)
    book1 = {'id': 123, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'}
    book2 = {'id': 456, 'title': 'Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    targetBook = None

    if book1['id'] == bookId:
        targetBook = book1
    if book2['id'] == bookId:
        targetBook = book2

    context = {'book': targetBook} # book is the variable name accessible by the template
    return render(request, 'bookmodule/show.html', context)

def index (request):
    return render (request, "bookmodule/index.html")

def list_books (request):
    return render (request, 'bookmodule/list_books.html')

def viewbook (request, bookId):
    return render (request, 'bookmodule/one_book.html')

def aboutus (request):
    return render (request, 'bookmodule/aboutus.html')

def links_view(request):
    return render(request, 'bookmodule/links.html')

def formatting_view(request):
    return render(request, 'bookmodule/formatting.html')

def listing_view(request):
    return render(request, 'bookmodule/listing.html')

def tables_view(request):
    return render(request, 'bookmodule/tables.html')


def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]


def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower():
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True
            
            if contained:
                newBooks.append(item)
                
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})
        
    return render(request, 'bookmodule/search.html')

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')  
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=1).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')


    # Task 1: Price <= 80 using Q
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})

# Task 2: edition > 3 AND (title contains 'qu' OR author contains 'qu')
def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})

# Task 3: Opposite of Task 2 -> NOT (edition > 3) AND NOT (title contains 'qu' OR author contains 'qu')
def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) & ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})

# Task 4: Order books by title
def lab8_task4(request):
    books = Book.objects.order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price'),
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})

def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count('student'))
    return render(request, 'bookmodule/lab8_task7.html', {'cities': cities})


# Task 1: List books with transient availability percentage
def lab9_task1(request):
    total_stock = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0
    books = list(Book.objects.all())
    for book in books:
        book.availability_pct = round((book.quantity / total_stock) * 100, 2) if total_stock > 0 else 0
    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books,
        'total_stock': total_stock,
    })


# Task 2: Publishers annotated with total book stock
def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


# Task 3: Oldest book (earliest pubdate) for each publisher
def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_pubdate=Min('book__pubdate'))
    oldest_books = []
    for pub in publishers:
        book = None
        if pub.oldest_pubdate:
            book = Book.objects.filter(publisher=pub, pubdate=pub.oldest_pubdate).first()
        oldest_books.append({'publisher': pub, 'book': book})
    return render(request, 'bookmodule/lab9_task3.html', {'oldest_books': oldest_books})

# Task 4: Avg, min, and max book price per publisher
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price'),
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


# Task 5: Publishers with count of highly rated books (e.g., rating >= 4)
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4)),
        total_quantity=Sum('book__quantity'),
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


# Task 6: Count of books per publisher where price > 50 and 1 <= quantity < 5
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_book_count=Count(
            'book',
            filter=Q(book__price__gt=50) & Q(book__quantity__gte=1) & Q(book__quantity__lt=5)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})

def listbooks_part1(request):
    books = Book.objects.select_related('publisher').prefetch_related('authors').all()
    return render(request, 'bookmodule/lab9_part1_listbooks.html', {'books': books})

def addbook_part1(request):
    if request.method == 'POST':
        publisher_id = request.POST.get('publisher')
        publisher = Publisher.objects.filter(id=publisher_id).first() if publisher_id else None

        book = Book.objects.create(
            title=request.POST.get('title'),
            price=float(request.POST.get('price') or 0.0),
            quantity=int(request.POST.get('quantity') or 1),
            rating=int(request.POST.get('rating') or 1),
            pubdate=timezone.now(),
            publisher=publisher,
        )
        author_ids = request.POST.getlist('authors')
        if author_ids:
            book.authors.set(author_ids)
        return redirect('books.lab9_part1.listbooks')

    context = {
        'publishers': Publisher.objects.all(),
        'authors': Author.objects.all(),
    }
    return render(request, 'bookmodule/lab9_part1_addbook.html', context)


def editbook_part1(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        publisher_id = request.POST.get('publisher')
        book.publisher = Publisher.objects.filter(id=publisher_id).first() if publisher_id else None
        book.title = request.POST.get('title')
        book.price = float(request.POST.get('price') or 0.0)
        book.quantity = int(request.POST.get('quantity') or 1)
        book.rating = int(request.POST.get('rating') or 1)
        book.save()

        author_ids = request.POST.getlist('authors')
        book.authors.set(author_ids)
        return redirect('books.lab9_part1.listbooks')

    context = {
        'book': book,
        'publishers': Publisher.objects.all(),
        'authors': Author.objects.all(),
        'selected_author_ids': list(book.authors.values_list('id', flat=True)),
    }
    return render(request, 'bookmodule/lab9_part1_editbook.html', context)


def deletebook_part1(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab9_part1.listbooks')
def listbooks_part2(request):
    books = Book.objects.select_related('publisher').prefetch_related('authors').all()
    return render(request, 'bookmodule/lab9_part2_listbooks.html', {'books': books})


def addbook_part2(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab9_part2.listbooks')
    else:
        form = BookForm()
    return render(request, 'bookmodule/lab9_part2_addbook.html', {'form': form})


def editbook_part2(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books.lab9_part2.listbooks')
    else:
        form = BookForm(instance=book)
    return render(request, 'bookmodule/lab9_part2_editbook.html', {'form': form})


def deletebook_part2(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab9_part2.listbooks')