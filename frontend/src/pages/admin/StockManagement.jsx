import { useState, useEffect } from 'react'
import { productsAPI } from '../../services/api'
import Card from '../../components/ui/Card'
import Button from '../../components/ui/Button'
import LoadingSpinner from '../../components/ui/LoadingSpinner'
import toast from 'react-hot-toast'

const StockManagement = () => {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [editingStock, setEditingStock] = useState(null)
  const [newStock, setNewStock] = useState('')

  useEffect(() => {
    fetchProducts()
  }, [])

  const fetchProducts = async () => {
    try {
      setLoading(true)
      const response = await productsAPI.getProducts({ page: 1, page_size: 100 })
      setProducts(response.data.items)
    } catch (error) {
      console.error('Error fetching products:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleStockUpdate = async () => {
    try {
      await productsAPI.updateProduct(editingStock.id, {
        stock_quantity: parseInt(newStock),
      })
      toast.success('Stock updated successfully!')
      setEditingStock(null)
      setNewStock('')
      fetchProducts()
    } catch (error) {
      console.error('Error updating stock:', error)
    }
  }

  const openStockModal = (product) => {
    setEditingStock(product)
    setNewStock(product.stock_quantity.toString())
  }

  if (loading) {
    return <LoadingSpinner />
  }

  return (
    <div>
      <div className="mb-6">
        <h2 className="text-2xl font-semibold text-gray-900">Stock Management</h2>
        <p className="text-gray-600 mt-1">Update product stock quantities</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {products.map((product) => (
          <Card key={product.id} className="p-4">
            <h3 className="font-semibold text-gray-900 mb-2">{product.name}</h3>
            <p className="text-sm text-gray-600 mb-3">SKU: {product.sku}</p>
            <div className="flex items-center justify-between mb-4">
              <span className="text-gray-600">Current Stock:</span>
              <span className={`text-lg font-bold ${
                product.stock_quantity > 10 ? 'text-green-600' :
                product.stock_quantity > 0 ? 'text-yellow-600' :
                'text-red-600'
              }`}>
                {product.stock_quantity}
              </span>
            </div>
            <Button
              variant="outline"
              size="sm"
              className="w-full"
              onClick={() => openStockModal(product)}
            >
              Update Stock
            </Button>
          </Card>
        ))}
      </div>

      {/* Stock Update Modal */}
      {editingStock && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <Card className="max-w-md w-full">
            <h3 className="text-xl font-semibold mb-4">Update Stock</h3>
            <div className="space-y-4">
              <div>
                <p className="text-sm text-gray-600 mb-2">Product: {editingStock.name}</p>
                <p className="text-sm text-gray-600 mb-4">Current Stock: {editingStock.stock_quantity}</p>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  New Stock Quantity
                </label>
                <input
                  type="number"
                  min="0"
                  value={newStock}
                  onChange={(e) => setNewStock(e.target.value)}
                  className="input"
                />
              </div>
              <div className="flex space-x-3">
                <Button
                  variant="primary"
                  onClick={handleStockUpdate}
                  className="flex-1"
                >
                  Update
                </Button>
                <Button
                  variant="secondary"
                  onClick={() => {
                    setEditingStock(null)
                    setNewStock('')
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

export default StockManagement
