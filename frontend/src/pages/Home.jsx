import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import ProductCard from '../components/products/ProductCard'
import CategoryStrip from '../components/home/CategoryStrip'
import HeroCarousel from '../components/home/HeroCarousel'
import FlashDeals from '../components/home/FlashDeals'
import SkeletonCard from '../components/ui/SkeletonCard'
import SkeletonBanner from '../components/ui/SkeletonBanner'

const mockProducts = [
  {
    id: 1,
    name: 'Wireless Noise Cancelling Headphones',
    description: 'Over-ear, 35dB ANC, 50H battery, quick charge',
    price: 149.99,
    original_price: 219.99,
    image_url: 'https://images.unsplash.com/photo-1518444028785-8fbcd101ebb9?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 34,
    is_active: true,
    rating: 4.6,
    reviews: 986,
  },
  {
    id: 2,
    name: 'Smartwatch Series 7 AMOLED',
    description: 'SpO2 tracking, GPS, 14-day battery, fast charge',
    price: 189.0,
    original_price: 299.0,
    image_url: 'https://images.unsplash.com/photo-1519744792095-2f2205e87b6f?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 58,
    is_active: true,
    rating: 4.5,
    reviews: 1241,
  },
  {
    id: 3,
    name: 'Premium Leather Backpack',
    description: 'Water-resistant, laptop sleeve, travel friendly',
    price: 89.0,
    original_price: 129.0,
    image_url: 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 76,
    is_active: true,
    rating: 4.4,
    reviews: 812,
  },
  {
    id: 4,
    name: '4K Ultra HD Smart TV 55"',
    description: 'Dolby Vision, HDR10+, 30W speakers, PatchWall',
    price: 499.0,
    original_price: 799.0,
    image_url: 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?auto=format&fit=crop&w=1200&q=80',
    stock_quantity: 12,
    is_active: true,
    rating: 4.7,
    reviews: 432,
  },
  {
    id: 5,
    name: 'Professional DSLR Camera Kit',
    description: '24MP, 4K video, dual lens bundle, Wi‑Fi',
    price: 799.0,
    original_price: 999.0,
    image_url: 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?auto=format&fit=crop&w=1200&q=80',
    stock_quantity: 19,
    is_active: true,
    rating: 4.8,
    reviews: 290,
  },
  {
    id: 6,
    name: 'Ergonomic Mesh Office Chair',
    description: 'Lumbar support, breathable mesh, adjustable height',
    price: 169.0,
    original_price: 229.0,
    image_url: 'https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 43,
    is_active: true,
    rating: 4.2,
    reviews: 652,
  },
  {
    id: 7,
    name: 'Kitchen Stand Mixer Pro',
    description: '5L bowl, 8 speeds, dough hook & whisk attachments',
    price: 129.0,
    original_price: 199.0,
    image_url: 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 28,
    is_active: true,
    rating: 4.3,
    reviews: 315,
  },
  {
    id: 8,
    name: 'Running Shoes - CloudFoam',
    description: 'Lightweight, breathable knit, responsive cushioning',
    price: 79.0,
    original_price: 119.0,
    image_url: 'https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=800&q=80',
    stock_quantity: 64,
    is_active: true,
    rating: 4.5,
    reviews: 1021,
  },
]

const Home = () => {
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const t = setTimeout(() => setLoading(false), 900)
    return () => clearTimeout(t)
  }, [])

  const renderGrid = (items) => (
    <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      {loading
        ? Array.from({ length: 4 }).map((_, i) => <SkeletonCard key={i} />)
        : items.map((product) => <ProductCard key={product.id} product={product} />)}
    </div>
  )

  return (
    <div className="min-h-screen space-y-10">
      {loading ? <SkeletonBanner /> : <HeroCarousel />}
      <CategoryStrip />
      <FlashDeals />

      {/* Product Sections */}
      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <h2 className="text-xl md:text-2xl font-extrabold text-gray-900">Trending Now</h2>
          <motion.a whileHover={{ x: 3 }} href="/products" className="text-primary-600 font-semibold">
            View all
          </motion.a>
        </div>
        {renderGrid(mockProducts.slice(0, 4))}
      </section>

      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <h2 className="text-xl md:text-2xl font-extrabold text-gray-900">Best Sellers</h2>
          <motion.a whileHover={{ x: 3 }} href="/products" className="text-primary-600 font-semibold">
            Explore
          </motion.a>
        </div>
        {renderGrid(mockProducts.slice(2, 6))}
      </section>

      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <h2 className="text-xl md:text-2xl font-extrabold text-gray-900">New Arrivals</h2>
          <motion.a whileHover={{ x: 3 }} href="/products" className="text-primary-600 font-semibold">
            Shop now
          </motion.a>
        </div>
        {renderGrid(mockProducts.slice(4, 8))}
      </section>

      {/* Festival Promo */}
      <section className="rounded-3xl bg-gradient-to-r from-primary-600 via-violet-600 to-amber-500 text-white shadow-card overflow-hidden">
        <div className="grid md:grid-cols-2 gap-6 items-center p-10">
          <div className="space-y-4">
            <p className="inline-flex px-3 py-1 rounded-full bg-white/20 border border-white/30 text-xs font-semibold">
              Festival Specials
            </p>
            <h3 className="text-3xl md:text-4xl font-black leading-tight">Big Savings on Top Brands</h3>
            <p className="text-white/90">
              Extra bank offers, exchange benefits, and exclusive bundles for the season. Shop the
              deals before they end.
            </p>
            <div className="flex gap-3">
              <a
                href="/products"
                className="px-5 py-3 rounded-full bg-white text-primary-700 font-semibold shadow-hover hover:scale-[1.02] transition"
              >
                Grab Offers
              </a>
              <a
                href="/products"
                className="px-5 py-3 rounded-full border border-white/40 text-white font-semibold hover:bg-white/10 transition"
              >
                View Details
              </a>
            </div>
          </div>
          <div className="relative">
            <img
              src="https://images.unsplash.com/photo-1489515217757-5fd1be406fef?auto=format&fit=crop&w=1200&q=80"
              alt="Festival sale"
              className="w-full rounded-2xl shadow-2xl border border-white/20"
            />
            <div className="absolute -bottom-4 -left-4 bg-white text-primary-700 px-4 py-3 rounded-2xl shadow-card">
              <p className="text-sm font-semibold">Up to 75% OFF</p>
              <p className="text-xs text-gray-500">On electronics & appliances</p>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home
