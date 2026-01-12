import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { ordersAPI } from '../services/api'
import Card from '../components/ui/Card'
import LoadingSpinner from '../components/ui/LoadingSpinner'
import ErrorPage from '../components/ui/ErrorPage'

const OrderDetail = () => {
  const { id } = useParams()
  const navigate = useNavigate()
  const [order, setOrder] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchOrder()
  }, [id])

  const fetchOrder = async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await ordersAPI.getOrder(id)
      setOrder(response.data)
    } catch (err) {
      setError('Failed to load order details')
      console.error('Error fetching order:', err)
    } finally {
      setLoading(false)
    }
  }

  const getStatusBadge = (status) => {
    const statusConfig = {
      pending: { class: 'bg-yellow-100 text-yellow-800', label: 'Pending' },
      processing: { class: 'bg-blue-100 text-blue-800', label: 'Processing' },
      shipped: { class: 'bg-purple-100 text-purple-800', label: 'Shipped' },
      delivered: { class: 'bg-green-100 text-green-800', label: 'Delivered' },
      cancelled: { class: 'bg-red-100 text-red-800', label: 'Cancelled' },
    }
    const config = statusConfig[status] || statusConfig.pending
    return <span className={`badge ${config.class}`}>{config.label}</span>
  }

  if (loading) {
    return <LoadingSpinner />
  }

  if (error || !order) {
    return <ErrorPage message={error || 'Order not found'} />
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="mb-6">
        <button
          onClick={() => navigate('/orders')}
          className="text-primary-600 hover:text-primary-700 mb-4 flex items-center"
        >
          ← Back to Orders
        </button>
        <h1 className="text-4xl font-bold text-gray-900 mb-2">
          Order #{order.order_number}
        </h1>
        <p className="text-gray-600">
          Placed on {new Date(order.created_at).toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit',
          })}
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6 mb-6">
        {/* Order Status */}
        <Card>
          <h2 className="text-xl font-semibold mb-4">Order Status</h2>
          <div className="space-y-3">
            <div className="flex justify-between">
              <span className="text-gray-600">Status:</span>
              {getStatusBadge(order.status)}
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600">Payment Status:</span>
              <span className={`badge ${
                order.payment_status === 'paid' ? 'bg-green-100 text-green-800' :
                order.payment_status === 'failed' ? 'bg-red-100 text-red-800' :
                'bg-yellow-100 text-yellow-800'
              }`}>
                {order.payment_status.charAt(0).toUpperCase() + order.payment_status.slice(1)}
              </span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600">Payment Method:</span>
              <span className="font-medium">{order.payment_method}</span>
            </div>
          </div>
        </Card>

        {/* Shipping Info */}
        <Card>
          <h2 className="text-xl font-semibold mb-4">Shipping Information</h2>
          <div className="space-y-2">
            <p className="text-gray-700">
              <span className="font-medium">Address:</span>
              <br />
              {order.shipping_address}
            </p>
          </div>
        </Card>
      </div>

      {/* Order Items */}
      <Card className="mb-6">
        <h2 className="text-xl font-semibold mb-4">Order Items</h2>
        <div className="space-y-4">
          {order.order_items && order.order_items.length > 0 ? (
            order.order_items.map((item) => (
              <div
                key={item.id}
                className="flex items-center justify-between p-4 bg-gray-50 rounded-lg"
              >
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-900">
                    {item.product_name || `Product #${item.product_id}`}
                  </h3>
                  <p className="text-sm text-gray-600">
                    Quantity: {item.quantity} × ${parseFloat(item.price).toFixed(2)}
                  </p>
                </div>
                <div className="text-right">
                  <p className="text-lg font-bold text-gray-900">
                    ${(parseFloat(item.price) * item.quantity).toFixed(2)}
                  </p>
                </div>
              </div>
            ))
          ) : (
            <p className="text-gray-500">No items found</p>
          )}
        </div>
      </Card>

      {/* Order Summary */}
      <Card>
        <div className="flex justify-between items-center">
          <h2 className="text-xl font-semibold">Order Total</h2>
          <p className="text-3xl font-bold text-primary-600">
            ${parseFloat(order.total_amount).toFixed(2)}
          </p>
        </div>
      </Card>
    </div>
  )
}

export default OrderDetail
