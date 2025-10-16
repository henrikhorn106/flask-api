# Flask Books API

A simple RESTful API built with Flask for managing a collection of books. Features include rate limiting, pagination, filtering, and comprehensive logging.

## Features

- ✅ RESTful API endpoints for CRUD operations
- 🔒 Rate limiting (10 requests per minute per endpoint)
- 📄 Pagination support for large datasets
- 🔍 Filter books by author
- 📝 Request logging
- ⚡ JSON request/response handling
- 🛡️ Input validation and error handling

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/henrikhorn106/flask-api.git
cd flask-api
```

2. Create and activate a virtual environment (recommended):
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install flask flask-limiter requests
```

## Usage

### Starting the Server

Run the Flask application:

```bash
python app.py
```

The API will be available at `http://localhost:5000`

### Using the Client Script

The repository includes `api_requests.py` with helper functions to interact with the API:

```python
from api_requests import get_books, add_books, read_books

# Get books with pagination
books = get_books(page=1, limit=10)

# Add multiple books
status = add_books(5)

# Read and display books
read_books(10)
```

## API Endpoints

### Base URL
```
http://localhost:5000/api
```

### Rate Limiting
All endpoints are rate-limited to **10 requests per minute** per IP address.

---

### GET `/api/books`
Get a list of books with optional pagination and filtering.

**Query Parameters:**
- `page` (optional, default: 1) - Page number for pagination
- `limit` (optional, default: 10) - Number of books per page
- `author` (optional) - Filter books by author name

**Example Requests:**
```bash
# Get all books (paginated)
curl http://localhost:5000/api/books

# Get books with custom pagination
curl http://localhost:5000/api/books?page=2&limit=5

# Filter books by author
curl http://localhost:5000/api/books?author=George%20Orwell
```

**Success Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald"
  },
  {
    "id": 2,
    "title": "1984",
    "author": "George Orwell"
  }
]
```

---

### POST `/api/books`
Create a new book.

**Request Body:**
```json
{
  "title": "To Kill a Mockingbird",
  "author": "Harper Lee"
}
```

**Example Request:**
```bash
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{"title": "To Kill a Mockingbird", "author": "Harper Lee"}'
```

**Success Response (201 Created):**
```json
{
  "id": 3,
  "title": "To Kill a Mockingbird",
  "author": "Harper Lee"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Invalid book data"
}
```

---

### PUT `/api/books/<id>`
Update an existing book.

**URL Parameters:**
- `id` (required) - Book ID

**Request Body:**
```json
{
  "title": "Updated Title",
  "author": "Updated Author"
}
```

**Example Request:**
```bash
curl -X PUT http://localhost:5000/api/books/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "The Great Gatsby (Updated)", "author": "F. Scott Fitzgerald"}'
```

**Success Response (200 OK):**
```json
{
  "id": 1,
  "title": "The Great Gatsby (Updated)",
  "author": "F. Scott Fitzgerald"
}
```

**Error Response (404 Not Found):**
```
Empty response with 404 status code
```

---

### DELETE `/api/books/<id>`
Delete a book.

**URL Parameters:**
- `id` (required) - Book ID

**Example Request:**
```bash
curl -X DELETE http://localhost:5000/api/books/1
```

**Success Response (200 OK):**
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald"
}
```

**Error Response (404 Not Found):**
```
Empty response with 404 status code
```

## Project Structure

```
flask-api/
├── app.py              # Main Flask application
├── api_requests.py     # Client helper functions
├── README.md           # Project documentation
└── .gitignore          # Git ignore file
```

## Error Handling

The API handles the following error cases:

| Status Code | Description |
|------------|-------------|
| 200 OK | Successful GET, PUT, DELETE requests |
| 201 Created | Successful POST request |
| 400 Bad Request | Invalid or missing required fields |
| 404 Not Found | Resource or endpoint not found |
| 405 Method Not Allowed | HTTP method not supported for endpoint |
| 429 Too Many Requests | Rate limit exceeded (10 requests/minute) |

**Error Response Format:**
```json
{
  "error": "Error message description"
}
```

## Logging

The application logs all requests with timestamps:

```
2025-10-17 10:30:45 INFO: GET request received for /api/books
2025-10-17 10:31:12 INFO: POST request received for /api/books
```

Logs include:
- Timestamp
- Log level (INFO, WARNING, ERROR)
- Request method and endpoint

## Initial Data

The API starts with two sample books:

1. **The Great Gatsby** by F. Scott Fitzgerald
2. **1984** by George Orwell

## Development

### Adding More Books

Use the provided `api_requests.py` script:

```python
# Add 10 books programmatically
add_books(10)
```

### Testing the API

You can test the API using:

**cURL:**
```bash
curl http://localhost:5000/api/books
```

**Python requests:**
```python
import requests

response = requests.get('http://localhost:5000/api/books')
print(response.json())
```

**Postman or Insomnia:**
Import the endpoints and test interactively.

## Configuration

### Changing the Host/Port

Edit `app.py`:

```python
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # Modify port here
```

### Adjusting Rate Limits

Modify the rate limit decorator in `app.py`:

```python
@limiter.limit("10/minute")  # Change to desired limit
```

## Limitations

- Data is stored in memory (not persistent)
- Books list resets when the server restarts
- No authentication or authorization
- Single-threaded development server

## Future Enhancements

Potential improvements for this API:

- [ ] Add database integration (SQLite, PostgreSQL)
- [ ] Implement authentication (JWT, OAuth)
- [ ] Add search functionality
- [ ] Include unit tests
- [ ] Add API documentation with Swagger/OpenAPI
- [ ] Implement data persistence
- [ ] Add book categories/genres
- [ ] Include ISBN validation

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Henrik Horn
- GitHub: [@henrikhorn106](https://github.com/henrikhorn106)

## Acknowledgments

- Flask framework and community
- Flask-Limiter for rate limiting functionality