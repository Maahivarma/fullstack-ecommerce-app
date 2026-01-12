# 🛍️ Full-Stack E-Commerce Application

A modern, production-ready full-stack e-commerce application built with **FastAPI** (backend) and **React** (frontend). Features include user authentication, product management, shopping cart, order processing, payment integration, and an admin dashboard.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Quick Start](#-quick-start)
- [API Documentation](#-api-documentation)
- [Frontend Guide](#-frontend-guide)
- [Deployment](#-deployment)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### User Features
- 🔐 **Authentication & Authorization**
  - User registration and login
  - JWT-based authentication with refresh tokens
  - Password hashing with bcrypt
  - Protected routes
  - Role-based access control (Admin/User)

- 🛍️ **Product Browsing**
  - Product listing with pagination
  - Search functionality
  - Category filtering
  - Product detail pages
  - Responsive grid layout

- 🛒 **Shopping Cart**
  - Add/remove items
  - Update quantities
  - Real-time total calculation
  - Persistent cart (saved to database)
  - Stock validation

- 📦 **Order Management**
  - Place orders from cart
  - Order history with status tracking
  - Order details view
  - Order status badges
  - Payment integration

### Admin Features
- 📊 **Admin Dashboard**
  - Product management (CRUD)
  - Order management
  - Stock management
  - User management
  - Analytics overview

- 🎛️ **Product Management**
  - Create, edit, delete products
  - Category management
  - Stock quantity updates
  - Product activation/deactivation
  - Image URL support

- 📋 **Order Management**
  - View all orders
  - Update order status
  - Track payment status
  - Customer information

### Technical Features
- 🚀 **Performance**
  - Fast API responses
  - Optimized database queries
  - Connection pooling
  - Pagination for large datasets

- 🔒 **Security**
  - JWT authentication
  - Password hashing
  - CORS configuration
  - Input validation
  - SQL injection protection

- 🎨 **UI/UX**
  - Modern, responsive design
  - Tailwind CSS styling
  - Loading states
  - Error handling
  - Toast notifications
  - Empty states
  - Smooth animations

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Pydantic** - Data validation using Python type annotations
- **JWT** - JSON Web Tokens for authentication
- **Bcrypt** - Password hashing
- **Alembic** - Database migrations
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI library
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **React Hot Toast** - Toast notifications
- **Context API** - State management

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Vercel** - Frontend hosting
- **Render** - Backend hosting

## 📁 Project Structure

```
fullstack-ecommerce-app/
├── app/                          # Backend application
│   ├── auth/                     # Authentication utilities
│   │   ├── dependencies.py      # Auth dependencies
│   │   └── jwt.py                # JWT utilities
│   ├── core/                     # Core configuration
│   │   ├── config.py             # App settings
│   │   ├── security.py           # Security utilities
│   │   ├── exceptions.py         # Custom exceptions
│   │   └── docs.py               # API documentation examples
│   ├── database/                 # Database configuration
│   │   ├── base.py               # Base models
│   │   ├── session.py            # Database session
│   │   └── connection.py         # Connection utilities
│   ├── models/                   # SQLAlchemy models
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── cart.py
│   │   ├── order.py
│   │   └── payment.py
│   ├── schemas/                  # Pydantic schemas
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── cart.py
│   │   ├── order.py
│   │   └── payment.py
│   ├── routers/                  # API routes
│   │   ├── auth.py
│   │   ├── products.py
│   │   ├── cart.py
│   │   ├── orders.py
│   │   └── payments.py
│   ├── services/                 # Business logic
│   │   ├── user_service.py
│   │   ├── product_service.py
│   │   ├── cart_service.py
│   │   ├── order_service.py
│   │   └── payment_service.py
│   └── utils/                   # Utilities
│       └── pagination.py
├── frontend/                     # Frontend application
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── auth/            # Auth components
│   │   │   ├── layout/          # Layout components
│   │   │   ├── products/        # Product components
│   │   │   └── ui/              # UI components
│   │   ├── contexts/            # React contexts
│   │   │   ├── AuthContext.jsx
│   │   │   └── CartContext.jsx
│   │   ├── pages/               # Page components
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Products.jsx
│   │   │   ├── ProductDetail.jsx
│   │   │   ├── Cart.jsx
│   │   │   ├── OrderHistory.jsx
│   │   │   └── admin/           # Admin pages
│   │   ├── services/            # API services
│   │   │   └── api.js
│   │   └── utils/               # Utilities
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── alembic/                      # Database migrations
├── main.py                       # FastAPI app entry point
├── requirements.txt              # Python dependencies
├── docker-compose.yml            # Docker Compose config
├── Dockerfile                    # Dockerfile
├── Procfile                      # Render deployment config
├── render.yaml                   # Render configuration
├── vercel.json                   # Vercel configuration
└── README.md                     # This file
```

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.11+**
- **Node.js 18+** and npm
- **PostgreSQL 15+**
- **Git**
- **Docker** (optional, for containerized deployment)

## 🚀 Quick Start

### Backend Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/fullstack-ecommerce-app.git
   cd fullstack-ecommerce-app
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

6. **Start the server**:
   ```bash
   uvicorn main:app --reload
   ```

   Backend will be available at `http://localhost:8000`
   API docs at `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your API URL
   ```

4. **Start development server**:
   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:3000`

### Docker Setup (Alternative)

1. **Build and start containers**:
   ```bash
   docker-compose up -d
   ```

2. **Access the application**:
   - Frontend: `http://localhost:3000`
   - Backend: `http://localhost:8000`
   - Database: `localhost:5432`

## 📚 API Documentation

### Base URL
```
Development: http://localhost:8000/api/v1
Production: https://your-backend.onrender.com/api/v1
```

### Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

### Endpoints

#### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user
- `POST /auth/refresh` - Refresh access token

#### Products
- `GET /products` - Get all products (with pagination, search, filters)
- `GET /products/{id}` - Get product by ID
- `POST /products` - Create product (Admin only)
- `PUT /products/{id}` - Update product (Admin only)
- `DELETE /products/{id}` - Delete product (Admin only)
- `GET /products/categories` - Get all categories

#### Cart
- `GET /cart` - Get user's cart
- `POST /cart/items` - Add item to cart
- `PUT /cart/items/{id}` - Update cart item
- `DELETE /cart/items/{id}` - Remove cart item
- `DELETE /cart` - Clear cart

#### Orders
- `POST /orders` - Create order
- `GET /orders/my-orders` - Get user's orders
- `GET /orders` - Get all orders (Admin only)
- `GET /orders/{id}` - Get order by ID
- `PATCH /orders/{id}/status` - Update order status (Admin only)

#### Payments
- `POST /payments` - Create payment
- `POST /payments/{id}/process` - Process payment
- `GET /payments/{id}` - Get payment details

### Interactive API Documentation

FastAPI provides automatic interactive API documentation:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🎨 Frontend Guide

### Key Features

- **Responsive Design**: Works on mobile, tablet, and desktop
- **Real-time Updates**: Cart and order updates reflect immediately
- **Error Handling**: User-friendly error messages
- **Loading States**: Visual feedback during API calls
- **Toast Notifications**: Success and error notifications

### Pages

- **Home** (`/`) - Landing page with hero section
- **Products** (`/products`) - Product listing with filters
- **Product Detail** (`/products/:id`) - Individual product page
- **Cart** (`/cart`) - Shopping cart (protected)
- **Orders** (`/orders`) - Order history (protected)
- **Order Detail** (`/orders/:id`) - Order details (protected)
- **Admin Dashboard** (`/admin`) - Admin panel (admin only)

### State Management

- **AuthContext**: Manages user authentication state
- **CartContext**: Manages shopping cart state
- Both contexts persist data via API calls

## 🚢 Deployment

### Backend (Render)

1. **Connect Repository**:
   - Go to Render Dashboard
   - Create new Web Service
   - Connect GitHub repository

2. **Configure Service**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Environment: Python 3

3. **Set Environment Variables**:
   - `DATABASE_URL` (from PostgreSQL service)
   - `SECRET_KEY`
   - `CORS_ORIGINS` (frontend URL)

4. **Create Database**:
   - Create PostgreSQL service
   - Copy `DATABASE_URL` to Web Service

### Frontend (Vercel)

1. **Connect Repository**:
   - Go to Vercel Dashboard
   - Import GitHub repository

2. **Configure Project**:
   - Framework: Vite
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`

3. **Set Environment Variables**:
   - `VITE_API_URL` (backend URL)

See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed deployment instructions.

## 📸 Screenshots

### Home Page
![Home Page](./screenshots/home.png)
*Landing page with hero section and feature highlights*

### Products Page
![Products Page](./screenshots/products.png)
*Product listing with search and category filters*

### Product Detail
![Product Detail](./screenshots/product-detail.png)
*Individual product page with add to cart functionality*

### Shopping Cart
![Shopping Cart](./screenshots/cart.png)
*Shopping cart with quantity controls and checkout*

### Order History
![Order History](./screenshots/orders.png)
*User order history with status tracking*

### Admin Dashboard
![Admin Dashboard](./screenshots/admin-dashboard.png)
*Admin dashboard with product, order, and stock management*

### Login Page
![Login Page](./screenshots/login.png)
*User authentication page*

> **Note**: Add your actual screenshots to the `screenshots/` directory

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write meaningful commit messages
- Add tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Your Name** - [GitHub](https://github.com/yourusername)

## 🙏 Acknowledgments

- FastAPI team for the amazing framework
- React team for the UI library
- Tailwind CSS for the utility-first CSS framework
- All open-source contributors

## 📞 Support

For support, email your-email@example.com or open an issue in the repository.

## 🔗 Links

- **Live Demo**: [Frontend](https://your-app.vercel.app) | [Backend API](https://your-backend.onrender.com/docs)
- **Documentation**: [API Docs](./API_ENDPOINTS_GUIDE.md) | [Deployment Guide](./DEPLOYMENT.md)
- **Issues**: [GitHub Issues](https://github.com/yourusername/fullstack-ecommerce-app/issues)

---

⭐ If you find this project helpful, please give it a star!
