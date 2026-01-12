# E-commerce Frontend

Modern React frontend for the e-commerce application built with Vite, Tailwind CSS, React Router, and Context API.

## Features

- 🎨 Modern UI with Tailwind CSS
- 🔐 JWT Authentication
- 🛍️ Product browsing with search and filters
- 🛒 Shopping cart management
- 📱 Fully responsive design
- ⚡ Fast development with Vite
- 🎯 Type-safe with PropTypes

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **React Router** - Routing
- **Axios** - HTTP client
- **React Hot Toast** - Notifications
- **Context API** - State management

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn

### Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Create `.env` file:**
   ```env
   VITE_API_URL=http://localhost:8000/api/v1
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

4. **Open browser:**
   Navigate to http://localhost:3000

## Project Structure

```
frontend/
├── src/
│   ├── components/       # Reusable components
│   │   ├── auth/         # Authentication components
│   │   ├── layout/       # Layout components (Navbar, etc.)
│   │   ├── products/     # Product-related components
│   │   └── ui/           # UI components (Button, Card, etc.)
│   ├── contexts/         # React Context providers
│   │   ├── AuthContext.jsx
│   │   └── CartContext.jsx
│   ├── pages/            # Page components
│   │   ├── Home.jsx
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── Products.jsx
│   │   ├── ProductDetail.jsx
│   │   └── Cart.jsx
│   ├── services/         # API services
│   │   └── api.js
│   ├── utils/            # Utility functions
│   │   └── icons.jsx
│   ├── App.jsx           # Main app component
│   ├── main.jsx          # Entry point
│   └── index.css         # Global styles
├── public/               # Static assets
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## Features Overview

### Authentication
- User registration with validation
- Login with JWT tokens
- Protected routes
- Auto token refresh

### Products
- Product listing with pagination
- Search functionality
- Category filtering
- Product detail page
- Responsive grid layout

### Shopping Cart
- Add/remove items
- Update quantities
- Real-time total calculation
- Persistent cart (via API)
- Checkout flow

## API Integration

The frontend connects to the FastAPI backend at `http://localhost:8000/api/v1`.

Make sure the backend is running before starting the frontend.

## Styling

The app uses Tailwind CSS with a custom theme:
- Primary colors: Blue shades
- Secondary colors: Purple shades
- Custom components: Buttons, cards, badges
- Responsive breakpoints
- Hover effects and animations

## Environment Variables

Create a `.env` file in the frontend directory:

```env
VITE_API_URL=http://localhost:8000/api/v1
```

## Production Build

```bash
npm run build
```

The build output will be in the `dist` directory.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
