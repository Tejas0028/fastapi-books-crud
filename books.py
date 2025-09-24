from fastapi import FastAPI,Body

app = FastAPI()


BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'Science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'Maths'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'Maths'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'History'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'History'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'Maths'}
]


@app.get("/books")
async def get_all_books():
    return BOOKS


@app.get("/books/{book_title}")
async def get_book_by_title(book_title:str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book


@app.get("/books/by_category/")
async def get_book_by_category(category:str):
    book_category = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            book_category.append(book)
    return book_category


@app.get("/books/by_author/")
async def get_all_book_by_author(author: str):
    all_book_by_author = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            all_book_by_author.append(book)
    return all_book_by_author


@app.get("/books/by_author/{book_author}/")
async def get_all_book_by_author_query(book_author: str):
    get_book_by_author_query = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold():
            get_book_by_author_query.append(book)
    return get_book_by_author_query


@app.get("/books/{book_author}/")
async def get_author_category_by_query(book_author:str, category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and \
                book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return


@app.post("/books/create_book")
async def create_book(new_book = Body()):
    BOOKS.append(new_book)


@app.put("/books/update_book")
async def update_book(updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book


@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break