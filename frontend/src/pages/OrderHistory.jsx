import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { ordersAPI } from '../services/api'
import Card from '../components/ui/Card'
import Button from '../components/ui/Button'
import { ArrowRightIcon } from '../utils/icons'
import LoadingSpinner from '../components/ui/LoadingSpinner'
import EmptyState from '../components/ui/EmptyState'

const OrderHistory = () => {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)
  const [pagination, setPagination] = useState({
    page: 1,
    page_size: 10,
    total: 0,
    pages: 0,
  })

  useEffect(() => {
    fetchOrders()
  }, [pagination.page])

  const fetchOrders = async () => {
    try {
      setLoading(true)
      const response = await ordersAPI.getMyOrders({
        page: pagination.page,
        page_size: pagination.page_size,
      })
      setOrders(response.data.items)
      setPagination(prev => ({
        ...prev,
        total: response.data.total,
        pages: response.data.pages,
      }))
    } catch (error) {
      console.error('Error fetching orders:', error)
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

  const getPaymentStatusBadge = (status) => {
    const statusConfig = {
      paid: { class: 'bg-green-100 text-green-800', label: 'Paid' },
      pending: { class: 'bg-yellow-100 text-yellow-800', label: 'Pending' },
      failed: { class: 'bg-red-100 text-red-800', label: 'Failed' },
      refunded: { class: 'bg-gray-100 text-gray-800', label: 'Refunded' },
    }
    const config = statusConfig[status] || statusConfig.pending
    return <span className={`badge ${config.class}`}>{config.label}</span>
  }

  if (loading && orders.length === 0) {
    return <LoadingSpinner />
  }

  if (orders.length === 0) {
    return (
      <EmptyState
        icon="📦"
        title="No Orders Yet"
        description="You haven't placed any orders yet. Start shopping to see your order history here."
        action={
          <Link to="/products">
            <Button>Browse Products</Button>
          </Link>
        }
      />
    )
  }

  return (
    <div className="max-w-6xl mx-auto">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-gray-900 mb-2">Order History</h1>
        <p className="text-gray-600">View all your past orders and their status</p>
      </div>

      <div className="space-y-4">
        {orders.map((order) => (
          <Card key={order.id} className="p-6 hover:shadow-hover transition-all">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
              {/* Order Info */}
              <div className="flex-1">
                <div className="flex items-center justify-between mb-3">
                  <div>
                    <h3 className="text-xl font-semibold text-gray-900">
                      Order #{order.order_number}
                    </h3>
                    <p className="text-sm text-gray-500 mt-1">
                      Placed on {new Date(order.created_at).toLocaleDateString('en-US', {
                        year: 'numeric',
                        month: 'long',
                        day: 'numeric',
                      })}
                    </p>
                  </div>
                  <div className="flex flex-col items-end gap-2">
                    {getStatusBadge(order.status)}
                    {getPaymentStatusBadge(order.payment_status)}
                  </div>
                </div>

                {/* Order Items */}
                {order.order_items && order.order_items.length > 0 && (
                  <div className="mb-3">
                    <p className="text-sm text-gray-600 mb-2">
                      {order.order_items.length} item{order.order_items.length > 1 ? 's' : ''}
                    </p>
                    <div className="space-y-1">
                      {order.order_items.slice(0, 3).map((item) => (
                        <div key={item.id} className="text-sm text-gray-700">
                          {item.product_name || `Product #${item.product_id}`} × {item.quantity} - $
                          {parseFloat(item.price).toFixed(2)}
                        </div>
                      ))}
                      {order.order_items.length > 3 && (
                        <p className="text-sm text-gray-500">
                          +{order.order_items.length - 3} more item{order.order_items.length - 3 > 1 ? 's' : ''}
                        </p>
                      )}
                    </div>
                  </div>
                )}

                {/* Shipping Address */}
                <p className="text-sm text-gray-600">
                  <span className="font-medium">Shipping to:</span> {order.shipping_address}
                </p>
              </div>

              {/* Order Total & Actions */}
              <div className="flex flex-col items-end gap-3 md:min-w-[200px]">
                <div className="text-right">
                  <p className="text-sm text-gray-600">Total Amount</p>
                  <p className="text-2xl font-bold text-primary-600">
                    ${parseFloat(order.total_amount).toFixed(2)}
                  </p>
                </div>
                <Link to={`/orders/${order.id}`}>
                  <Button variant="outline" className="flex items-center space-x-2">
                    <span>View Details</span>
                    <ArrowRightIcon className="w-4 h-4" />
                  </Button>
                </Link>
              </div>
            </div>
          </Card>
        ))}
      </div>

      {/* Pagination */}
      {pagination.pages > 1 && (
        <div className="flex items-center justify-center space-x-2 mt-8">
          <Button
            variant="outline"
            onClick={() => setPagination(prev => ({ ...prev, page: prev.page - 1 }))}
            disabled={pagination.page === 1}
          >
            Previous
          </Button>
          <span className="px-4 py-2 text-gray-700">
            Page {pagination.page} of {pagination.pages}
          </span>
          <Button
            variant="outline"
            onClick={() => setPagination(prev => ({ ...prev, page: prev.page + 1 }))}
            disabled={pagination.page >= pagination.pages}
          >
            Next
          </Button>
        </div>
      )}
    </div>
  )
}

export default OrderHistory
