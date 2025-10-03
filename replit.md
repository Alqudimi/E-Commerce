# E-Commerce Store

## Overview

This is a full-stack e-commerce application built with a FastAPI backend and React frontend. The application provides a complete online shopping experience with user authentication, product catalog management, shopping cart functionality, and order processing with Stripe payment integration.

## User Preferences

Preferred communication style: Simple, everyday language.

## Getting Started

### Admin Access
To access the admin dashboard and manage products:
- **Email:** admin@ecommerce.com
- **Password:** admin123

### Sample Data
The application comes pre-loaded with 6 sample products in two categories (Electronics and Accessories), each with real product images from Unsplash.

### User Features
1. **Browse Products:** View all products with search and category filters
2. **User Registration:** Create a new account from the Sign Up page
3. **Shopping Cart:** Add products to cart, adjust quantities, and view cart total
4. **Checkout:** Place orders (payment integration ready for Stripe)
5. **Order History:** View past orders with details

### Admin Features
1. **Product Management:** Create, edit, and delete products
2. **Order Monitoring:** View all orders from all users
3. **Inventory Control:** Manage stock levels for each product

## System Architecture

### Frontend Architecture

**Technology Stack:**
- React 18 with Vite as the build tool
- React Router for client-side routing
- TanStack Query for server state management
- Zustand for client-side state management
- Tailwind CSS for styling
- Stripe React components for payment processing

**Design Decisions:**
- **Vite over CRA**: Chosen for faster development builds and better performance
- **Zustand for State**: Lightweight state management solution (separate stores for auth and cart) instead of heavier alternatives like Redux
- **TanStack Query**: Handles server-side data fetching, caching, and synchronization
- **Proxy Configuration**: Vite dev server proxies `/api` requests to backend at port 8000, avoiding CORS issues in development

**State Management Strategy:**
- `authStore`: Manages user authentication state, token storage in localStorage
- `cartStore`: Manages shopping cart state with optimistic updates
- Server state cached and managed by TanStack Query

### Backend Architecture

**Technology Stack:**
- FastAPI web framework
- SQLAlchemy ORM for database operations
- Pydantic for data validation and settings management
- JWT-based authentication using python-jose
- Passlib with bcrypt for password hashing
- Stripe SDK for payment processing

**Design Decisions:**
- **RESTful API Design**: Clear resource-based endpoints (`/auth`, `/products`, `/cart`, `/orders`)
- **Dependency Injection**: FastAPI's dependency system used for database sessions and authentication
- **Role-Based Access**: Admin-only endpoints for product management
- **Token-Based Auth**: JWT tokens with configurable expiration (default 30 minutes)
- **CORS Middleware**: Allows all origins for development flexibility

**Database Schema:**
- **Users**: Email/username authentication, admin flag for elevated permissions
- **Products**: Catalog with pricing, inventory, categories, and images
- **Cart/CartItems**: One cart per user with many cart items
- **Orders/OrderItems**: Order history with relationship to original products

**Data Relationships:**
- One-to-One: User to Cart
- One-to-Many: User to Orders, Cart to CartItems, Product to CartItems/OrderItems
- Cascade deletions configured for cart items when cart is deleted

### External Dependencies

**Payment Processing:**
- **Stripe**: Integrated for payment intent creation and processing
- Configuration via `STRIPE_SECRET_KEY` and `STRIPE_PUBLISHABLE_KEY` environment variables
- Frontend uses Stripe.js and React Stripe components
- Backend creates payment intents and confirms payments

**Database:**
- SQLAlchemy ORM configured to work with SQL databases
- Connection string provided via `DATABASE_URL` environment variable
- Supports PostgreSQL, MySQL, SQLite, and other SQLAlchemy-compatible databases
- Schema auto-created on application startup via `Base.metadata.create_all()`

**Authentication & Security:**
- JWT tokens signed with `SECRET_KEY` (must be changed in production)
- HS256 algorithm for token signing
- OAuth2 password bearer scheme for protected endpoints
- Bcrypt password hashing with configurable rounds

**Development Tools:**
- Vite dev server with HMR for frontend
- FastAPI automatic OpenAPI documentation
- Tailwind CSS with PostCSS and Autoprefixer
- Development proxy from frontend (port 5000) to backend (port 8000)

**Environment Configuration:**
Required environment variables:
- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: JWT signing key (must be secure in production)
- `STRIPE_SECRET_KEY`: Stripe API secret key (optional)
- `STRIPE_PUBLISHABLE_KEY`: Stripe publishable key (optional)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)