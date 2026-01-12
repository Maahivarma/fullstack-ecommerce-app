import { useState, useEffect } from 'react'
import { ordersAPI } from '../../services/api'
import Card from '../../components/ui/Card'
import Button from '../../components/ui/Button'
import LoadingSpinner from '../../components/ui/LoadingSpinner'
import EmptyState from '../../components/ui/EmptyState'
import toast from 'react-hot-toast'

const OrderManagement = () => {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)
  const [pagination, setPagination] = useState({
    page: 1,
    page_size: 20,
    total: 0,
    pages: 0,
  })
  const [editingOrder, setEditingOrder] = useState(null)
  const [statusModal, setStatusModal] = useState(false)
  const [newStatus, setNewStatus] = useState('')

  useEffect(() => {
    fetchOrders()
  }, [pagination.page])

  const fetchOrders = async () => {
    try {
      setLoading(true)
      const response = await ordersAPI.getAllOrders({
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
      toast.error('Failed to load orders')
    } finally {
      setLoading(false)
    }
  }

  const handleStatusUpdate = async () => {
    try {
      await ordersAPI.updateOrderStatus(editingOrder.id, { status: newStatus })
      toast.success('Order status updated successfully!')
      setStatusModal(false)
      setEditingOrder(null)
      setNewStatus('')
      fetchOrders()
    } catch (error) {
      console.error('Error updating order status:', error)
    }
  }

  const openStatusModal = (order) => {
    setEditingOrder(order)
    setNewStatus(order.status)
    setStatusModal(true)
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

  if (loading && orders.length === 0) {
    return <LoadingSpinner />
  }

  return (
    <div>
      <div className="mb-6">
        <h2 className="text-2xl font-semibold text-gray-900">Order Management</h2>
        <p className="text-gray-600 mt-1">Manage and track all orders</p>
      </div>

      {orders.length === 0 ? (
        <EmptyState
          icon="📋"
          title="No Orders"
          description="No orders have been placed yet."
        />
      ) : (
        <>
          <div className="space-y-4">
            {orders.map((order) => (
              <Card key={order.id} className="p-6">
                <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
                  <div className="flex-1">
                    <div className="flex items-center justify-between mb-2">
                      <h3 className="text-lg font-semibold text-gray-900">
                        Order #{order.order_number}
                      </h3>
                      {getStatusBadge(order.status)}
                    </div>
                    <div className="grid md:grid-cols-3 gap-4 text-sm text-gray-600">
                      <div>
                        <span className="font-medium">Customer ID:</span> {order.user_id}
                      </div>
                      <div>
                        <span className="font-medium">Date:</span>{' '}
                        {new Date(order.created_at).toLocaleDateString()}
                      </div>
                      <div>
                        <span className="font-medium">Payment:</span>{' '}
                        <span className={`${
                          order.payment_status === 'paid' ? 'text-green-600' : 'text-yellow-600'
                        }`}>
                          {order.payment_status}
                        </span>
                      </div>
                    </div>
                    <p className="text-sm text-gray-600 mt-2">
                      <span className="font-medium">Shipping:</span> {order.shipping_address}
                    </p>
                  </div>
                  <div className="flex flex-col items-end gap-3">
                    <p className="text-2xl font-bold text-primary-600">
                      ${parseFloat(order.total_amount).toFixed(2)}
                    </p>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => openStatusModal(order)}
                    >
                      Update Status
                    </Button>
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
        </>
      )}

      {/* Status Update Modal */}
      {statusModal && editingOrder && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <Card className="max-w-md w-full">
            <h3 className="text-xl font-semibold mb-4">Update Order Status</h3>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Order Status
                </label>
                <select
                  value={newStatus}
                  onChange={(e) => setNewStatus(e.target.value)}
                  className="input"
                >
                  <option value="pending">Pending</option>
                  <option value="processing">Processing</option>
                  <option value="shipped">Shipped</option>
                  <option value="delivered">Delivered</option>
                  <option value="cancelled">Cancelled</option>
                </select>
              </div>
              <div className="flex space-x-3">
                <Button
                  variant="primary"
                  onClick={handleStatusUpdate}
                  className="flex-1"
                >
                  Update
                </Button>
                <Button
                  variant="secondary"
                  onClick={() => {
                    setStatusModal(false)
                    setEditingOrder(null)
                  }}
                  className="flex-1"
                >
                  Cancel
                </Button>
              </div>
            </div>
          </Card>
        </div>
      )}
    </div>
  )
}

export default OrderManagement
