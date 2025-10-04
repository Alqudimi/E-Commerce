# E-Shop - Full-Stack E-Commerce Platform

A modern, full-featured e-commerce web application built with FastAPI and React, featuring user authentication, product management, shopping cart functionality, and payment processing integration.

## Features

### Customer Features
- Browse products with search and category filters
- User registration and authentication
- Shopping cart with real-time updates
- Order placement and history
- Secure checkout process
- Responsive design for all devices

### Admin Features
- Product management (create, edit, delete)
- Inventory tracking and stock management
- Order monitoring across all users
- Category organization

## Tech Stack

### Frontend
- **React 18** - Modern UI library
- **Vite** - Fast build tool and dev server
- **React Router** - Client-side routing
- **TanStack Query** - Server state management
- **Zustand** - Client state management
- **Tailwind CSS** - Utility-first styling
- **Axios** - HTTP client
- **Stripe Elements** - Payment processing UI

### Backend
- **FastAPI** - High-performance Python web framework
- **SQLAlchemy** - Database ORM
- **PostgreSQL** - Production database
- **JWT Authentication** - Secure token-based auth
- **Passlib + Bcrypt** - Password hashing
- **Stripe API** - Payment processing
- **Pydantic** - Data validation

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL database

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Alqudimi/E-Commerce.git
cd E-Commerce
```

2. Install frontend dependencies:
```bash
cd frontend
npm install
```

3. Install backend dependencies:
```bash
cd backend
uv sync
```

4. Set up environment variables:
Create a `.env` file in the backend directory with:
```env
DATABASE_URL=postgresql://user:password@host:port/database
SECRET_KEY=your-secret-key-here
STRIPE_SECRET_KEY=your-stripe-secret-key
STRIPE_PUBLISHABLE_KEY=your-stripe-publishable-key
```

5. Initialize the database:
```bash
cd backend
uv run python seed_db.py
```

### Running Locally

Start the backend server:
```bash
cd backend
uv run uvicorn main:app --host localhost --port 8000 --reload
```

Start the frontend development server:
```bash
cd frontend
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Default Admin Credentials

**Email:** admin@ecommerce.com  
**Password:** admin123

## Project Structure

```
.
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── stores/         # State management
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── package.json
│   └── vite.config.js
├── backend/
│   ├── app/
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic
│   │   ├── utils/          # Helper functions
│   │   ├── config.py       # Configuration
│   │   ├── database.py     # Database setup
│   │   ├── models.py       # SQLAlchemy models
│   │   └── schemas.py      # Pydantic schemas
│   ├── main.py             # FastAPI app
│   └── seed_db.py          # Database initialization
├── pyproject.toml
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Products
- `GET /api/products` - List all products
- `GET /api/products/{id}` - Get product details
- `POST /api/products` - Create product (admin only)
- `PUT /api/products/{id}` - Update product (admin only)
- `DELETE /api/products/{id}` - Delete product (admin only)

### Cart
- `GET /api/cart` - Get user's cart
- `POST /api/cart/items` - Add item to cart
- `PUT /api/cart/items/{id}` - Update cart item
- `DELETE /api/cart/items/{id}` - Remove cart item
- `DELETE /api/cart` - Clear cart

### Orders
- `GET /api/orders` - Get user's orders
- `GET /api/orders/all` - Get all orders (admin only)
- `POST /api/orders` - Create new order

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

## Security Features

- Password hashing with bcrypt
- JWT token authentication
- CORS protection
- SQL injection prevention via ORM
- Input validation with Pydantic
- Secure secret management

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please open an issue in the repository.
