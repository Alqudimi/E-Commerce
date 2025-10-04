# API Documentation

Complete API reference for the E-Shop backend.

## Base URL

Development: `http://localhost:8000`  
Production: `https://your-domain.com`

## Authentication

The API uses JWT (JSON Web Token) authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-token>
```

### Register User

**POST** `/api/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "securepassword123"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "is_admin": false,
  "created_at": "2024-01-01T12:00:00Z"
}
```

### Login

**POST** `/api/auth/login`

Authenticate and receive access token.

**Request Body (Form Data):**
```
username: user@example.com
password: securepassword123
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Get Current User

**GET** `/api/auth/me`

Get authenticated user's profile.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "is_admin": false,
  "created_at": "2024-01-01T12:00:00Z"
}
```

## Products

### List Products

**GET** `/api/products`

Get all products with optional filtering.

**Query Parameters:**
- `search` (optional) - Search by product name
- `category` (optional) - Filter by category

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Wireless Headphones",
    "description": "Premium noise-cancelling wireless headphones",
    "price": 199.99,
    "category": "Electronics",
    "image_url": "https://...",
    "stock": 50,
    "created_at": "2024-01-01T12:00:00Z"
  }
]
```

### Get Product

**GET** `/api/products/{id}`

Get a single product by ID.

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Wireless Headphones",
  "description": "Premium noise-cancelling wireless headphones",
  "price": 199.99,
  "category": "Electronics",
  "image_url": "https://...",
  "stock": 50,
  "created_at": "2024-01-01T12:00:00Z"
}
```

### Create Product

**POST** `/api/products`

Create a new product (Admin only).

**Headers:**
```
Authorization: Bearer <admin-token>
```

**Request Body:**
```json
{
  "name": "New Product",
  "description": "Product description",
  "price": 99.99,
  "category": "Electronics",
  "image_url": "https://...",
  "stock": 100
}
```

**Response:** `201 Created`

### Update Product

**PUT** `/api/products/{id}`

Update a product (Admin only).

**Headers:**
```
Authorization: Bearer <admin-token>
```

**Request Body:**
```json
{
  "name": "Updated Product",
  "price": 89.99,
  "stock": 150
}
```

**Response:** `200 OK`

### Delete Product

**DELETE** `/api/products/{id}`

Delete a product (Admin only).

**Headers:**
```
Authorization: Bearer <admin-token>
```

**Response:** `204 No Content`

## Shopping Cart

### Get Cart

**GET** `/api/cart`

Get the current user's shopping cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "user_id": 1,
  "items": [
    {
      "id": 1,
      "product": {
        "id": 1,
        "name": "Wireless Headphones",
        "price": 199.99,
        "image_url": "https://..."
      },
      "quantity": 2
    }
  ],
  "total": 399.98
}
```

### Add to Cart

**POST** `/api/cart/items`

Add an item to the cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "product_id": 1,
  "quantity": 2
}
```

**Response:** `201 Created`

### Update Cart Item

**PUT** `/api/cart/items/{item_id}`

Update cart item quantity.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "quantity": 3
}
```

**Response:** `200 OK`

### Remove Cart Item

**DELETE** `/api/cart/items/{item_id}`

Remove an item from the cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `204 No Content`

### Clear Cart

**DELETE** `/api/cart`

Remove all items from the cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `204 No Content`

## Orders

### Get User Orders

**GET** `/api/orders`

Get all orders for the authenticated user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "user_id": 1,
    "total_amount": 399.98,
    "status": "completed",
    "payment_intent_id": "pi_...",
    "created_at": "2024-01-01T12:00:00Z",
    "items": [
      {
        "id": 1,
        "product": {
          "id": 1,
          "name": "Wireless Headphones",
          "image_url": "https://..."
        },
        "quantity": 2,
        "price": 199.99
      }
    ]
  }
]
```

### Get All Orders

**GET** `/api/orders/all`

Get all orders from all users (Admin only).

**Headers:**
```
Authorization: Bearer <admin-token>
```

**Response:** `200 OK`

### Create Order

**POST** `/api/orders`

Create a new order from the current cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "payment_method": "stripe"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "user_id": 1,
  "total_amount": 399.98,
  "status": "pending",
  "payment_intent_id": "pi_...",
  "created_at": "2024-01-01T12:00:00Z"
}
```

## Error Responses

The API uses standard HTTP status codes:

### 400 Bad Request
```json
{
  "detail": "Validation error message"
}
```

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 403 Forbidden
```json
{
  "detail": "Not enough permissions"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Rate Limiting

Currently, there are no rate limits implemented. In production, consider implementing rate limiting to prevent abuse.

## Pagination

For endpoints returning lists, pagination can be implemented using query parameters:
- `skip` - Number of records to skip (default: 0)
- `limit` - Maximum number of records to return (default: 100)

Example: `/api/products?skip=20&limit=10`

## Testing

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

Use these interfaces to test API endpoints directly in your browser.
