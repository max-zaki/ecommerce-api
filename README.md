# Flask + MySQL E-Commerce API

A minimal, production-ready REST API built with **Flask** and **MySQL** for managing users, products, and orders.

## Table of Contents

- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [API Reference](#api-reference)
  - [Users](#users)
  - [Products](#products)
  - [Orders](#orders)
- [Data Models](#data-models)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | Flask 3.1 |
| Database | MySQL |
| ORM | SQLAlchemy 2.0 |
| Serialization | Marshmallow + marshmallow-sqlalchemy |
| DB Driver | mysql-connector-python |

---

## Project Structure

```
ecommerce-api/
├── app.py            # Flask app, routes, and DB configuration
├── models.py         # SQLAlchemy models (User, Product, Order)
├── schemas.py        # Marshmallow schemas for serialization/validation
├── requirements.txt  # Python dependencies
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- MySQL server running locally

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/max-zaki/ecommerce-api.git
cd ecommerce-api
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Create the MySQL database**

```sql
CREATE DATABASE ecommerce_api_db;
```

4. **Configure credentials**

Open `app.py` and update the database credentials:

```python
MYSQL_USER = "root"
MYSQL_RAW_PASSWORD = "YOUR_PASSWORD_HERE"
```

5. **Run the app**

```bash
python app.py
```

The server starts at `http://127.0.0.1:5000` in debug mode. Tables are created automatically on first run.

---

## API Reference

All responses are JSON. Error responses include an HTTP status code and a message.

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/users` | Get all users |
| `GET` | `/users/<id>` | Get a single user by ID |
| `POST` | `/users/` | Create a new user |
| `PUT` | `/users/<id>` | Update an existing user (partial updates supported) |
| `DELETE` | `/users/<id>` | Delete a user |

**Create / Update User — example request body:**

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "address": "123 Main St"
}
```

---

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/products` | Get all products |
| `GET` | `/products/<id>` | Get a single product by ID |
| `POST` | `/products/` | Create a new product |
| `PUT` | `/products/<id>` | Update a product (partial updates supported) |
| `DELETE` | `/products/<id>` | Delete a product |

**Create / Update Product — example request body:**

```json
{
  "product_name": "Wireless Keyboard",
  "price": 49.99
}
```

---

### Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/orders` | Create a new order |
| `PUT` | `/orders/<order_id>/add_product/<product_id>` | Add a product to an order |
| `DELETE` | `/orders/<order_id>/remove_product/<product_id>` | Remove a product from an order |
| `GET` | `/orders/user/<user_id>` | Get all orders belonging to a user |
| `GET` | `/orders/<order_id>/products` | Get all products in an order |

**Create Order — example request body:**

```json
{
  "user_id": 1,
  "order_date": "2026-02-25T14:30:00",
  "products": [5, 6, 12]
}
```

> `order_date` is optional and defaults to the current timestamp.
> `products` is a list of product IDs to attach to the order at creation time.

---

## Data Models

### User

| Field | Type | Constraints |
|-------|------|-------------|
| `id` | Integer | Primary key, auto-increment |
| `name` | String(120) | Required |
| `email` | String(120) | Required, unique |
| `address` | String(255) | Optional |

### Product

| Field | Type | Constraints |
|-------|------|-------------|
| `id` | Integer | Primary key, auto-increment |
| `product_name` | String(150) | Required |
| `price` | Float | Required |

### Order

| Field | Type | Constraints |
|-------|------|-------------|
| `id` | Integer | Primary key, auto-increment |
| `order_date` | DateTime | Defaults to current timestamp |
| `user_id` | Integer | Foreign key → `users.id`, required |

Orders and Products share a **many-to-many** relationship via the `order_product` join table, which enforces a unique constraint on `(order_id, product_id)` pairs.
