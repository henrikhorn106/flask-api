import logging
from flask import Flask, jsonify, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Flask config
app = Flask(__name__)
limiter = Limiter(app=app, key_func=get_remote_address)
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s', datefmt='%Y-%m-%d %H:%M:%S')


# List of books
books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
    {"id": 2, "title": "1984", "author": "George Orwell"}
]


# Helper functions
def find_book_by_id(book_id):
    """ Find the book with the id `book_id`.
    If there is no book with this id, return None. """
    book = [book for book in books if book['id'] == book_id]
    if book == []:
        return None
    return book[0]


def validate_book_data(data):
    if "title" not in data or "author" not in data:
        return False
    return True


# App routes
@app.route('/api/books', methods=['GET', 'POST'])
@limiter.limit("10/minute")  # Limit to 10 requests per minute
def handle_books():
    if request.method == 'POST':
        app.logger.info('POST request received for /api/books')  # Log a message

        # Get the new book data from the client
        new_book = request.get_json()

        if not validate_book_data(new_book):
            return jsonify({"error": "Invalid book data"}), 400
        
        # Generate a new ID for the book
        new_id = max(book['id'] for book in books) + 1
        new_book['id'] = new_id
        
        # Add the new book to our list
        books.append(new_book)
        
        # Return the new book data to the client
        return jsonify(new_book), 201

    if request.method == 'GET':
        app.logger.info('GET request received for /api/books')  # Log a message

        # Handle the GET request
        author = request.args.get('author')
        page = int(request.args.get('page', 1))

        limit = int(request.args.get('limit', 10))

        start_index = (page - 1) * limit
        end_index = start_index + limit

        paginated_books = books[start_index:end_index]


        if author:
            filtered_books = [book for book in books if book.get('author') == author]
            return jsonify(filtered_books)
        else:
            return jsonify(paginated_books)


@app.route('/api/books/<int:id>', methods=['PUT'])
@limiter.limit("10/minute")  # Limit to 10 requests per minute
def handle_book(id):
    app.logger.info('PUT request received for /api/books')  # Log a message

    # Find the book with the given ID
    book = find_book_by_id(id)

    # If the book wasn't found, return a 404 error
    if book is None:
        return '', 404

    # Update the book with the new data
    new_data = request.get_json()
    book.update(new_data)

    # Return the updated book
    return jsonify(book)


@app.route('/api/books/<int:id>', methods=['DELETE'])
@limiter.limit("10/minute")  # Limit to 10 requests per minute
def delete_book(id):
    app.logger.info('PUT request received for /api/books')  # Log a message

    # Find the book with the given ID
    book = find_book_by_id(id)

    # If the book wasn't found, return a 404 error
    if book is None:
        return '', 404

    # Remove the book from the list
    books.remove(book)

    # Return the deleted book
    return jsonify(book)


@app.errorhandler(404)
def not_found_error(error):
    return jsonify({"error": "Not Found"}), 404


@app.errorhandler(405)
def method_not_allowed_error(error):
    return jsonify({"error": "Method Not Allowed"}), 405


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
