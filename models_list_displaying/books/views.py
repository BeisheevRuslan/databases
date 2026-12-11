import datetime

from django.shortcuts import render, redirect, get_object_or_404

from books.models import Book


def index(request):
    return redirect('books')


def books_view(request):
    books = Book.objects.all()
    template = 'books/books_list.html'
    context = {'books': books}
    return render(request, template, context)


def books_by_date(request, pub_date):
    template = 'books/books_by_date.html'
    date = datetime.datetime.strptime(pub_date, '%Y-%m-%d').date()
    books = Book.objects.filter(pub_date=date)
    if books.count() == 0:
        return redirect('books')

    prev_book = Book.objects.filter(pub_date__lt=date).order_by('-pub_date').first()
    prev_pub_date = prev_book.pub_date if prev_book else None

    next_book = Book.objects.filter(pub_date__gt=date).order_by('pub_date').first()
    next_pub_date = next_book.pub_date if next_book else None

    context = {'books': books,
               'prev_pub_date': prev_pub_date,
               'next_pub_date': next_pub_date,
               'current_date': date,
               }

    return render(request, template, context)
