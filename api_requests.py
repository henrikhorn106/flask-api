import requests


def get_books(page, limit):
    parameter = {
        "page": page,
        "limit": limit
    }
    res = requests.get('https://ultraepisode-alertflorida-5000.codio.io/api/books', params=parameter)

    return res.json()


def add_books(amount):
    for i in range(amount):
        data = { 
            "title": f"Title {i + 1}",
            "author": f"Author {i + 1}"
            }
        res = requests.post('https://ultraepisode-alertflorida-5000.codio.io/api/books',json=data)

    
    return res.status_code


def read_books(amount):
    books = get_books(page=1, limit=amount)
    for book in books:
        print(f"Read {book['title']} by {book['author']}")


# print(add_books(100))
# print(get_books(1, 100))
# read_books(100)