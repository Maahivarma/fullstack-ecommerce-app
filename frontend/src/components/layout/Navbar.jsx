import { Link, useNavigate } from 'react-router-dom'
import { useState } from 'react'
import { useAuth } from '../../contexts/AuthContext'
import { useCart } from '../../contexts/CartContext'
import { ShoppingCartIcon, UserIcon, LogOutIcon, SearchIcon } from '../../utils/icons'

const Navbar = () => {
  const { user, isAuthenticated, logout } = useAuth()
  const { cartItemCount } = useCart()
  const navigate = useNavigate()
  const [search, setSearch] = useState('')

  const handleLogout = () => {
    logout()
    navigate('/')
  }

  const handleSearch = (e) => {
    e.preventDefault()
    if (search.trim()) {
      navigate(`/products?search=${encodeURIComponent(search.trim())}`)
    } else {
      navigate('/products')
    }
  }

  return (
    <nav className="sticky top-0 z-50 bg-white/90 backdrop-blur border-b border-primary-100 shadow-soft">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-16 gap-4">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-2 group">
            <div className="h-10 w-10 rounded-xl bg-gradient-to-br from-primary-500 to-amber-400 flex items-center justify-center shadow-card">
              <span className="text-white font-black text-xl">E</span>
            </div>
            <div className="leading-tight">
              <p className="text-xl font-extrabold text-primary-700 group-hover:text-primary-800 transition-colors">
                E-Shop
              </p>
              <p className="text-xs text-gray-500">Mega Deals</p>
            </div>
          </Link>

          {/* Search */}
          <form
            onSubmit={handleSearch}
            className="flex-1 hidden lg:flex items-center bg-white rounded-full shadow-soft border border-primary-100 px-3 py-1.5 focus-within:ring-2 focus-within:ring-primary-300 transition"
          >
            <SearchIcon className="w-5 h-5 text-primary-500" />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              type="text"
              placeholder="Search for products, brands and more"
              className="flex-1 px-3 py-1 outline-none text-sm"
            />
            <button
              type="submit"
              className="px-4 py-1.5 text-sm font-semibold text-white rounded-full bg-gradient-to-r from-primary-500 to-amber-500 hover:shadow-hover transition"
            >
              Search
            </button>
          </form>

          {/* Quick links */}
          <div className="hidden md:flex items-center gap-4 text-sm font-semibold">
            <Link
              to="/products"
              className="text-gray-700 hover:text-primary-600 transition"
            >
              Products
            </Link>
            <div className="relative group">
              <button className="text-gray-700 hover:text-primary-600 transition inline-flex items-center gap-1">
                Categories
                <span className="text-xs text-amber-500">▼</span>
              </button>
              <div className="absolute left-0 mt-2 w-48 bg-white rounded-xl shadow-hover border border-primary-100 opacity-0 group-hover:opacity-100 pointer-events-none group-hover:pointer-events-auto transition">
                <div className="p-3 space-y-2">
                  {['Electronics', 'Fashion', 'Home', 'Grocery', 'Beauty', 'Deals'].map((item) => (
                    <Link
                      key={item}
                      to="/products"
                      className="block px-3 py-2 rounded-lg hover:bg-primary-50 text-gray-700 hover:text-primary-700"
                    >
                      {item}
                    </Link>
                  ))}
                </div>
              </div>
            </div>
            <Link
              to="/products"
              className="text-amber-600 hover:text-amber-700 transition"
            >
              Offer Zone
            </Link>
          </div>

          {/* Actions */}
          <div className="flex items-center space-x-3">
            <Link
              to="/cart"
              className="relative px-3 py-2 rounded-full bg-primary-50 text-primary-700 hover:bg-primary-100 transition flex items-center gap-2 shadow-soft"
            >
              <ShoppingCartIcon className="w-5 h-5" />
              <span className="hidden sm:inline font-semibold">Cart</span>
              {cartItemCount > 0 && (
                <span className="absolute -top-1 -right-1 bg-amber-500 text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center shadow">
                  {cartItemCount}
                </span>
              )}
            </Link>

            {isAuthenticated ? (
              <div className="flex items-center gap-3">
                <div className="hidden sm:flex items-center gap-2 px-3 py-2 rounded-full bg-white border border-primary-100 shadow-soft">
                  <UserIcon className="w-5 h-5 text-primary-600" />
                  <span className="text-sm font-semibold text-gray-800">{user?.name}</span>
                </div>
                <button
                  onClick={handleLogout}
                  className="px-4 py-2 rounded-full text-sm font-semibold bg-gradient-to-r from-amber-500 to-flamingo-500 text-white shadow-hover transition hover:scale-[1.02]"
                >
                  Logout
                </button>
              </div>
            ) : (
              <div className="flex items-center gap-2">
                <Link
                  to="/login"
                  className="px-4 py-2 rounded-full text-sm font-semibold bg-white border border-primary-200 text-primary-700 hover:bg-primary-50 transition shadow-soft"
                >
                  Login
                </Link>
                <Link
                  to="/register"
                  className="px-4 py-2 rounded-full text-sm font-semibold bg-gradient-to-r from-primary-500 to-violet-500 text-white shadow-hover transition hover:scale-[1.02]"
                >
                  Sign Up
                </Link>
              </div>
            )}
          </div>
        </div>

        {/* Mobile search */}
        <form
          onSubmit={handleSearch}
          className="flex lg:hidden items-center gap-2 bg-white border border-primary-100 rounded-xl shadow-soft px-3 py-2 mb-3"
        >
          <SearchIcon className="w-5 h-5 text-primary-500" />
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            type="text"
            placeholder="Search products..."
            className="flex-1 text-sm outline-none"
          />
          <button
            type="submit"
            className="px-3 py-1.5 text-xs font-semibold text-white rounded-lg bg-gradient-to-r from-primary-500 to-amber-500 hover:shadow-hover transition"
          >
            Go
          </button>
        </form>
      </div>
    </nav>
  )
}

export default Navbar
