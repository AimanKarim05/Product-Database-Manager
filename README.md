# Product Database Manager

A Python-based product database management system that uses SQLite to store, retrieve, update, and delete product information.

This project was developed to strengthen my understanding of database management, SQL CRUD operations, and Python integration with relational databases.

## Features

- Add new products to the database.
- Retrieve and search products by category.
- Update product prices.
- Restock existing products.
- Delete products from the database.
- Sort products by price.
- Practise stock reduction and quantity validation.
- Execute parameterized SQL queries.

## Technologies Used

- Python
- SQL
- SQLite
- Python sqlite3 module

## Database Structure

The system uses a `Products` table with the following structure:

| Column | Data Type | Description |
|---|---|---|
| ID | INTEGER | Unique product identifier |
| Name | TEXT | Product name |
| Category | TEXT | Product category |
| Price | REAL | Product price |
| Quantity | INTEGER | Available stock |

## CRUD Operations

| Operation | Description |
|---|---|
| Create | Add new products |
| Read | Retrieve and search product information |
| Update | Modify prices and stock quantities |
| Delete | Remove products from the database |

## Learning Objectives

Through this project, I developed practical experience with:

- Relational database fundamentals.
- SQL CRUD operations.
- Connecting Python to SQLite databases.
- Parameterized queries and SQL injection prevention.
- Database cursors and query execution.
- Retrieving records using `fetchone()` and `fetchall()`.
- Committing database changes.
- Integrating SQL queries into Python functions.

## Getting Started

1. Clone this repository.
2. Open the project in your preferred Python IDE.
3. Run the main Python script.

SQLite is included in Python's standard library, so no additional packages are required for the database connection.

## Future Improvements

- Object-oriented database management.
- Improved exception handling and input validation.
- Automated unit and integration testing.
- Supplier and order management.
- Relational database design with multiple tables.
- Graphical user interface.
- REST API integration using FastAPI.

## Project Purpose

This project is part of my software engineering learning roadmap
