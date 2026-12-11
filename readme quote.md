# Quote Generator with History

A random quote generator built with Python Flask, an external API and SQLite.

## Features

- Fetch random quotes from DummyJSON API.
- Display quote content and author.
- Save each generated quote in SQLite.
- Display previously generated quotes.
- Refresh quote history.
- Responsive user interface.
- Persistent database storage.

## Technologies

- Python
- Flask
- Requests
- SQLite
- HTML
- CSS
- JavaScript
- DummyJSON API

## External API

https://dummyjson.com/quotes/random

## Installation

1. Install Python 3.
2. Open this folder in VS Code.
3. Create environment:

   py -3 -m venv .venv

4. Install dependencies:

   .venv\Scripts\python.exe -m pip install -r requirements.txt

5. Run application:

   .venv\Scripts\python.exe app.py

6. Open:

   http://127.0.0.1:5000

## Database

SQLite database is automatically created at:

instance/quotes.db

The application saves every successfully fetched quote in the database.

## Project Structure

Quote-Generator-with-History/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- templates/
|   |-- index.html
|
|-- static/
|   |-- style.css
|   |-- script.js
|
|-- instance/
    |-- quotes.db (created automatically)

## Author

Vishnuharan V S
