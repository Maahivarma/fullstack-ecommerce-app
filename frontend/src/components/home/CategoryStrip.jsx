import { motion } from 'framer-motion'

const categories = [
  { name: 'Electronics', icon: '🔌', bg: 'from-primary-500 to-primary-700' },
  { name: 'Fashion', icon: '👗', bg: 'from-flamingo-500 to-amber-500' },
  { name: 'Home', icon: '🏠', bg: 'from-violet-500 to-primary-500' },
  { name: 'Grocery', icon: '🛒', bg: 'from-amber-500 to-amber-600' },
  { name: 'Beauty', icon: '💄', bg: 'from-flamingo-400 to-flamingo-600' },
  { name: 'Deals', icon: '🔥', bg: 'from-forest-500 to-primary-500' },
  { name: 'Mobiles', icon: '📱', bg: 'from-primary-600 to-violet-600' },
  { name: 'Appliances', icon: '🍳', bg: 'from-amber-400 to-primary-500' },
]

const CategoryStrip = () => {
  return (
    <div className="relative">
      <div className="flex items-center justify-between mb-3 px-1">
        <h2 className="text-lg md:text-xl font-extrabold text-gray-900">Shop by Category</h2>
        <p className="text-sm text-gray-500">Curated collections, quick access</p>
      </div>
      <div className="flex gap-4 overflow-x-auto pb-2 no-scrollbar">
        {categories.map((cat, idx) => (
          <motion.div
            key={cat.name}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: idx * 0.05 }}
            className="min-w-[120px]"
          >
          <div className={`h-full rounded-2xl p-4 text-white shadow-card bg-gradient-to-br ${cat.bg} cursor-pointer hover:scale-105 transition-transform`}>
            <div className={`bg-gradient-to-br ${cat.bg} rounded-xl p-3 w-fit shadow-soft mb-3`}>
                <span className="text-2xl">{cat.icon}</span>
              </div>
              <p className="text-sm font-semibold tracking-wide">{cat.name}</p>
              <p className="text-xs text-white/80 mt-1">Up to 60% off</p>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  )
}

export default CategoryStrip
