import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import Card from '../ui/Card'
import Button from '../ui/Button'
import { useCart } from '../../contexts/CartContext'
import { useAuth } from '../../contexts/AuthContext'
import { useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'

const ProductCard = ({ product }) => {
  const { addToCart } = useCart()
  const { isAuthenticated } = useAuth()
  const navigate = useNavigate()

  const rating = product?.rating ?? 4.3
  const reviews = product?.reviews ?? 120
  const original = product?.original_price ? parseFloat(product.original_price) : null
  const price = parseFloat(product.price)
  const discount =
    product?.discount_percentage ??
    (original ? Math.max(5, Math.round(((original - price) / original) * 100)) : 15)

  const handleAddToCart = async (e) => {
    e.preventDefault()
    e.stopPropagation()
    
    if (!isAuthenticated) {
      toast.error('Please login to add items to cart')
      navigate('/login')
      return
    }

    const result = await addToCart(product.id, 1)
    if (!result.success) {
      toast.error(result.error || 'Failed to add to cart')
    }
  }

  return (
    <Link to={`/products/${product.id}`} className="block h-full">
      <motion.div whileHover={{ y: -4 }} className="h-full">
        <Card className="h-full flex flex-col group animate-fade-in overflow-hidden">
          {/* Product Image */}
          <div className="relative overflow-hidden mb-4 bg-gradient-to-br from-primary-50 via-white to-amber-50 aspect-[4/5] rounded-2xl border border-primary-50">
            {product.image_url ? (
              <motion.img
                whileHover={{ scale: 1.05 }}
                src={product.image_url}
                alt={product.name}
                className="w-full h-full object-cover"
              />
            ) : (
              <div className="w-full h-full flex items-center justify-center text-gray-400">
                <svg className="w-20 h-20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
              </div>
            )}
            <div className="absolute top-3 left-3 bg-amber-500 text-white text-xs font-bold px-2 py-1 rounded-full shadow">
              {discount}% OFF
            </div>
            {!product.is_active && (
              <div className="absolute top-3 right-3 badge badge-danger">Out of Stock</div>
            )}
          </div>

          {/* Product Info */}
          <div className="flex-1 flex flex-col px-1 pb-1">
            <h3 className="text-base font-semibold text-gray-900 mb-1 group-hover:text-primary-600 transition-colors line-clamp-2">
              {product.name}
            </h3>

            {product.description && (
              <p className="text-xs text-gray-600 mb-2 line-clamp-2 flex-1">
                {product.description}
              </p>
            )}

            <div className="flex items-center gap-2 text-sm font-semibold text-amber-600 mb-2">
              <span className="bg-amber-100 text-amber-700 px-2 py-1 rounded-lg">
                ★ {rating.toFixed(1)}
              </span>
              <span className="text-gray-500 text-xs">({reviews}+ ratings)</span>
            </div>

            <div className="flex items-baseline gap-2 mt-auto">
              <p className="text-xl font-bold text-primary-700">
                ${price.toFixed(2)}
              </p>
              {original && (
                <p className="text-sm line-through text-gray-400">${original.toFixed(2)}</p>
              )}
            </div>

            {product.stock_quantity > 0 && (
              <p className="text-xs text-gray-500 mt-1">
                {product.stock_quantity} in stock • Fast delivery
              </p>
            )}

            <Button
              variant="primary"
              className="w-full mt-3 bg-gradient-to-r from-primary-500 to-amber-500 text-white hover:shadow-hover"
              onClick={handleAddToCart}
              disabled={!product.is_active || product.stock_quantity === 0}
            >
              {product.is_active && product.stock_quantity > 0 ? 'Add to Cart' : 'Out of Stock'}
            </Button>
          </div>
        </Card>
      </motion.div>
    </Link>
  )
}

export default ProductCard
