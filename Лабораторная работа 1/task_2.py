# TODO Найдите количество книг, которое можно разместить на дискете

disk_size = 1.44 * 1024 * 1024  # объём дискеты в байтах
pages = 100
lines = 50
chars = 25
char_size = 4  # байта на символ

book_size = pages * lines * chars * char_size  # объём одной книги в байтах

books = int(disk_size // book_size)

print("Количество книг, помещающихся на дискету:", books)
