from django.shortcuts import render
from django.http import HttpResponse
from .models import Book, User
from django.shortcuts import redirect




# Create your views here.
def index(request):
    return render(request, 'index.html')

def home(request):

    user_id = request.session.get('user_id')
    if not user_id:
       return redirect('login')
    return render(request, 'home.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username, password=password).first()
        if user:
           request.session['user_id'] = username
           return redirect('home')
        else:
              return render(request, 'login.html', {'error_message': 'Invalid credentials'})
    return render(request, 'login.html')
 
def logout(request):
    try:
        del request.session['user_id']
    except KeyError:
        pass
    return redirect('index')       

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        published_date = request.POST.get('published_date')
        stock = request.POST.get('stock')
        Book.objects.create(title=title, author=author, published_date=published_date, stock=stock)
        return render(request, 'add_book.html',{'message': 'Book added successfully!'})
    return render(request, 'add_book.html')
    

def view_books(request):    
    books = Book.objects.all()
    return render(request, 'view_books.html', {'books': books})

def update_book(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.published_date = request.POST.get('published_date')
        book.stock = request.POST.get('stock')
        book.save()
        return render(request, 'view_books.html', {'books': Book.objects.all(), 'message': 'Book updated successfully!'})
    return render(request, 'update_book.html', {'book': book})

def delete_book(request, book_id):
    book = Book.objects.get(id=book_id)
    book.delete()
    books = Book.objects.all()
    return render(request, 'view_books.html', { 'books': books, 'message': 'Book deleted successfully!'})