import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useCart } from '../contexts/CartContext'
import { useAuth } from '../contexts/AuthContext'
import Card from '../components/ui/Card'
import Button from '../components/ui/Button'
import LoadingSpinner from '../components/ui/LoadingSpinner'
import EmptyState from '../components/ui/EmptyState'
import { PlusIcon, MinusIcon, TrashIcon, ArrowRightIcon } from '../utils/icons'
import { ordersAPI, paymentsAPI } from '../services/api'
import toast from 'react-hot-toast'

const Cart = () => {
  const { cart, updateQuantity, removeFromCart, clearCart, cartTotal, fetchCart } = useCart()
  const { isAuthenticated } = useAuth()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [checkoutData, setCheckoutData] = useState({
    shipping_address: '',
    payment_method: 'credit_card',
  })

  const handleQuantityChange = async (itemId, newQuantity) => {
    if (newQuantity < 1) {
      await removeFromCart(itemId)
    } else {
      await updateQuantity(itemId, newQuantity)
    }
  }

  const handleRemove = async (itemId) => {
    if (window.confirm('Are you sure you want to remove this item?')) {
      await removeFromCart(itemId)
    }
  }

  const handleCheckout = async () => {
    if (!checkoutData.shipping_address.trim()) {
      toast.error('Please enter shipping address')
      return
    }

    if (!cart?.cart_items || cart.cart_items.length === 0) {
      toast.error('Your cart is empty')
      return
    }

    setLoading(true)
    try {
      // Create order
      const orderData = {
        shipping_address: checkoutData.shipping_address,
        payment_method: checkoutData.payment_method,
        order_items: cart.cart_items.map(item => ({
          product_id: item.product_id,
          quantity: item.quantity,
        })),
      }

      const orderResponse = await ordersAPI.createOrder(orderData)
      const order = orderResponse.data

      // Create payment
      const paymentResponse = await paymentsAPI.createPayment({
        order_id: order.id,
        amount: parseFloat(order.total_amount),
        payment_method: checkoutData.payment_method,
      })
      const payment = paymentResponse.data

      // Process payment
      await paymentsAPI.processPayment(payment.id)

      toast.success('Order placed successfully!')
      await fetchCart()
      navigate('/products')
    } catch (error) {
      console.error('Checkout error:', error)
    } finally {
      setLoading(false)
    }
  }

  if (!isAuthenticated) {
    return (
      <EmptyState
        icon="🔐"
        title="Login Required"
        description="Please login to view and manage your cart."
        action={
          <Button onClick={() => navigate('/login')}>Login</Button>
        }
      />
    )
  }

  if (!cart || !cart.cart_items || cart.cart_items.length === 0) {
    return (
      <EmptyState
        icon="🛒"
        title="Your cart is empty"
        description="Add some products to get started!"
        action={
          <Button onClick={() => navigate('/products')}>Browse Products</Button>
        }
      />
    )
  }

  return (
    <div className="max-w-6xl mx-auto">
      <h1 className="text-4xl font-bold text-gray-900 mb-8">Shopping Cart</h1>

      <div className="grid lg:grid-cols-3 gap-8">
        {/* Cart Items */}
        <div className="lg:col-span-2 space-y-4">
          {cart.cart_items.map((item) => (
            <Card key={item.id} className="p-4">
              <div className="flex items-center space-x-4">
                {/* Product Info */}
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-gray-900 mb-1">
                    {item.product_name || 'Product'}
                  </h3>
                  {item.product_price && (
                    <p className="text-primary-600 font-bold">
                      ${parseFloat(item.product_price).toFixed(2)} each
                    </p>
                  )}
                </div>

                {/* Quantity Controls */}
                <div className="flex items-center space-x-3">
                  <button
                    onClick={() => handleQuantityChange(item.id, item.quantity - 1)}
                    className="w-10 h-10 rounded-lg border border-gray-300 flex items-center justify-center hover:bg-gray-50"
                  >
                    <MinusIcon className="w-5 h-5" />
                  </button>
                  <span className="w-12 text-center font-medium">{item.quantity}</span>
                  <button
                    onClick={() => handleQuantityChange(item.id, item.quantity + 1)}
                    className="w-10 h-10 rounded-lg border border-gray-300 flex items-center justify-center hover:bg-gray-50"
                  >
                    <PlusIcon className="w-5 h-5" />
                  </button>
                </div>

                {/* Item Total */}
                <div className="text-right">
                  <p className="text-lg font-bold text-gray-900">
                    ${(parseFloat(item.product_price || 0) * item.quantity).toFixed(2)}
                  </p>
                </div>

                {/* Remove Button */}
                <button
                  onClick={() => handleRemove(item.id)}
                  className="text-red-600 hover:text-red-700 p-2"
                >
                  <TrashIcon className="w-5 h-5" />
                </button>
              </div>
            </Card>
          ))}

          {/* Clear Cart Button */}
          <div className="flex justify-end">
            <Button variant="danger" onClick={() => {
              if (window.confirm('Are you sure you want to clear your cart?')) {
                clearCart()
              }
            }}>
              Clear Cart
            </Button>
          </div>
        </div>

        {/* Checkout Summary */}
        <div className="lg:col-span-1">
          <Card className="sticky top-24">
            <h2 className="text-xl font-bold text-gray-900 mb-6">Order Summary</h2>

            {/* Shipping Address */}
            <div className="mb-4">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Shipping Address
              </label>
              <textarea
                value={checkoutData.shipping_address}
                onChange={(e) => setCheckoutData(prev => ({ ...prev, shipping_address: e.target.value }))}
                className="input h-24 resize-none"
                placeholder="Enter your shipping address"
              />
            </div>

            {/* Payment Method */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Payment Method
              </label>
              <select
                value={checkoutData.payment_method}
                onChange={(e) => setCheckoutData(prev => ({ ...prev, payment_method: e.target.value }))}
                className="input"
              >
                <option value="credit_card">Credit Card</option>
                <option value="debit_card">Debit Card</option>
                <option value="paypal">PayPal</option>
                <option value="bank_transfer">Bank Transfer</option>
                <option value="cash_on_delivery">Cash on Delivery</option>
              </select>
            </div>

            {/* Order Total */}
            <div className="border-t pt-4 mb-6 space-y-2">
              <div className="flex justify-between text-gray-600">
                <span>Subtotal:</span>
                <span>${cartTotal.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-gray-600">
                <span>Shipping:</span>
                <span>Free</span>
              </div>
              <div className="flex justify-between text-lg font-bold text-gray-900 pt-2 border-t">
                <span>Total:</span>
                <span className="text-primary-600">${cartTotal.toFixed(2)}</span>
              </div>
            </div>

            {/* Checkout Button */}
            <Button
              variant="primary"
              className="w-full"
              onClick={handleCheckout}
              loading={loading}
            >
              Proceed to Checkout
              <ArrowRightIcon className="w-5 h-5 ml-2" />
            </Button>
          </Card>
        </div>
      </div>
    </div>
  )
}

export default Cart
