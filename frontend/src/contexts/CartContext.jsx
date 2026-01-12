import { createContext, useContext, useState, useEffect } from 'react'
import { cartAPI } from '../services/api'
import { useAuth } from './AuthContext'
import toast from 'react-hot-toast'

const CartContext = createContext()

export const useCart = () => {
  const context = useContext(CartContext)
  if (!context) {
    throw new Error('useCart must be used within a CartProvider')
  }
  return context
}

export const CartProvider = ({ children }) => {
  const [cart, setCart] = useState(null)
  const [loading, setLoading] = useState(false)
  const { isAuthenticated } = useAuth()

  useEffect(() => {
    if (isAuthenticated) {
      fetchCart()
    } else {
      setCart(null)
    }
  }, [isAuthenticated])

  const fetchCart = async () => {
    if (!isAuthenticated) {
      setCart(null)
      return
    }
    try {
      setLoading(true)
      const response = await cartAPI.getCart()
      setCart(response.data)
    } catch (error) {
      // Don't show error if it's just because user is not authenticated
      if (error.response?.status !== 401) {
        console.error('Error fetching cart:', error)
      }
      setCart(null)
    } finally {
      setLoading(false)
    }
  }

  const addToCart = async (productId, quantity = 1) => {
    try {
      await cartAPI.addItem({ product_id: productId, quantity })
      await fetchCart()
      toast.success('Item added to cart!')
      return { success: true }
    } catch (error) {
      return { success: false, error: error.response?.data?.detail || 'Failed to add item' }
    }
  }

  const updateQuantity = async (itemId, quantity) => {
    try {
      await cartAPI.updateItem(itemId, { quantity })
      await fetchCart()
      toast.success('Cart updated!')
      return { success: true }
    } catch (error) {
      return { success: false, error: error.response?.data?.detail || 'Failed to update cart' }
    }
  }

  const removeFromCart = async (itemId) => {
    try {
      await cartAPI.removeItem(itemId)
      await fetchCart()
      toast.success('Item removed from cart!')
      return { success: true }
    } catch (error) {
      return { success: false, error: error.response?.data?.detail || 'Failed to remove item' }
    }
  }

  const clearCart = async () => {
    try {
      await cartAPI.clearCart()
      await fetchCart()
      toast.success('Cart cleared!')
      return { success: true }
    } catch (error) {
      return { success: false, error: error.response?.data?.detail || 'Failed to clear cart' }
    }
  }

  const cartItemCount = cart?.cart_items?.reduce((total, item) => total + item.quantity, 0) || 0
  const cartTotal = cart?.total_amount || 0

  const value = {
    cart,
    loading,
    addToCart,
    updateQuantity,
    removeFromCart,
    clearCart,
    fetchCart,
    cartItemCount,
    cartTotal,
  }

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>
}
