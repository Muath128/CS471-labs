from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('index2/<int:val1>/', views.index2),
    path('<int:bookId>', views.viewbook),
    path('', views.index, name= "books.index"),
    path('list_books/', views.list_books, name= "books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/links/', views.links_view, name="books.links"),
    path('html5/text/formatting/', views.formatting_view, name="books.formatting"),
    path('html5/listing/', views.listing_view, name="books.listing"),
    path('html5/tables/', views.tables_view, name="books.tables"),

    path('search/', views.search_books, name="books.search"),
    path('simple/query/', views.simple_query, name="books.simple_query"),
    path('complex/query/', views.complex_query, name="books.complex_query"),

    path('lab8/task1/', views.lab8_task1, name="books.lab8.task1"),
    path('lab8/task2/', views.lab8_task2, name="books.lab8.task2"),
    path('lab8/task3/', views.lab8_task3, name="books.lab8.task3"),
    path('lab8/task4/', views.lab8_task4, name="books.lab8.task4"),
    path('lab8/task5/', views.lab8_task5, name="books.lab8.task5"),
    path('lab8/task7/', views.lab8_task7, name="books.lab8.task7"),

    path('lab9/task1/', views.lab9_task1, name="books.lab9.task1"),
    path('lab9/task2/', views.lab9_task2, name="books.lab9.task2"),
    path('lab9/task3/', views.lab9_task3, name="books.lab9.task3"),
    path('lab9/task4/', views.lab9_task4, name="books.lab9.task4"),
    path('lab9/task5/', views.lab9_task5, name="books.lab9.task5"),
    path('lab9/task6/', views.lab9_task6, name="books.lab9.task6"),


    path('lab9_part1/listbooks', views.listbooks_part1, name='books.lab9_part1.listbooks'),
    path('lab9_part1/addbook', views.addbook_part1, name='books.lab9_part1.addbook'),
    path('lab9_part1/editbook/<int:id>', views.editbook_part1, name='books.lab9_part1.editbook'),
    path('lab9_part1/deletebook/<int:id>', views.deletebook_part1, name='books.lab9_part1.deletebook'),
    
    path('lab9_part2/listbooks', views.listbooks_part2, name='books.lab9_part2.listbooks'),
    path('lab9_part2/addbook', views.addbook_part2, name='books.lab9_part2.addbook'),
    path('lab9_part2/editbook/<int:id>', views.editbook_part2, name='books.lab9_part2.editbook'),
    path('lab9_part2/deletebook/<int:id>', views.deletebook_part2, name='books.lab9_part2.deletebook'),
]