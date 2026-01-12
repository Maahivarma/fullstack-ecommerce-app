import { useEffect, useState, useMemo } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import Button from '../ui/Button'
import { Link } from 'react-router-dom'

const slides = [
  {
    title: 'Mega Electronics Sale',
    subtitle: 'Up to 60% off on laptops, mobiles & accessories',
    cta: 'Shop Electronics',
    to: '/products',
    badge: 'Limited Time',
    image: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=1200&q=80',
    gradient: 'bg-gradient-hero',
  },
  {
    title: 'Fashion Festival',
    subtitle: 'Trendy fits, vibrant colors, fresh drops everyday',
    cta: 'Explore Fashion',
    to: '/products',
    badge: 'New Arrivals',
    image: 'https://images.unsplash.com/photo-1521572267360-ee0c2909d518?auto=format&fit=crop&w=1200&q=80',
    gradient: 'bg-gradient-cta',
  },
  {
    title: 'Home & Kitchen Bonanza',
    subtitle: 'Essentials, decor and appliances at festival prices',
    cta: 'Upgrade Home',
    to: '/products',
    badge: 'Hot Picks',
    image: 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=1200&q=80',
    gradient: 'bg-gradient-forest',
  },
]

const HeroCarousel = () => {
  const [index, setIndex] = useState(0)
  const current = useMemo(() => slides[index], [index])

  useEffect(() => {
    const timer = setInterval(() => {
      setIndex((prev) => (prev + 1) % slides.length)
    }, 5000)
    return () => clearInterval(timer)
  }, [])

  return (
    <div className="relative overflow-hidden rounded-3xl shadow-card bg-white">
      <div className="grid md:grid-cols-2 gap-6 md:gap-0 items-center">
        <div className={`p-8 md:p-10 text-white ${current.gradient} relative overflow-hidden`}>
          <div className="absolute inset-0 opacity-20 bg-[radial-gradient(circle_at_20%_20%,rgba(255,255,255,0.6),transparent_40%),radial-gradient(circle_at_80%_0%,rgba(255,255,255,0.4),transparent_35%)]" />
          <div className="relative space-y-4">
            <span className="inline-flex items-center px-3 py-1 rounded-full bg-white/15 border border-white/30 text-xs font-semibold backdrop-blur">
              {current.badge}
            </span>
            <AnimatePresence mode="wait">
              <motion.h1
                key={current.title}
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -12 }}
                transition={{ duration: 0.4 }}
                className="text-fluid-3xl md:text-4xl font-black leading-tight drop-shadow"
              >
                {current.title}
              </motion.h1>
            </AnimatePresence>
            <p className="text-base md:text-lg text-white/90 max-w-xl">
              {current.subtitle}
            </p>
            <div className="flex items-center gap-3 pt-2">
              <Link to={current.to}>
                <Button className="bg-white text-primary-700 hover:bg-primary-50 shadow-hover px-6">
                  {current.cta}
                </Button>
              </Link>
              <Link to="/products" className="text-white/90 font-semibold hover:text-white transition">
                View all deals →
              </Link>
            </div>
          </div>
          <div className="flex gap-2 absolute bottom-4 left-8">
            {slides.map((_, i) => (
              <button
                key={i}
                onClick={() => setIndex(i)}
                className={`h-2 rounded-full transition-all ${i === index ? 'w-8 bg-white' : 'w-2 bg-white/50'}`}
              />
            ))}
          </div>
        </div>

        <AnimatePresence mode="wait">
          <motion.div
            key={current.image}
            initial={{ opacity: 0, scale: 0.98 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.98 }}
            transition={{ duration: 0.5 }}
            className="relative h-72 md:h-full overflow-hidden rounded-3xl md:rounded-none"
          >
            <img
              src={current.image}
              alt={current.title}
              className="w-full h-full object-cover"
            />
            <div className="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent" />
          </motion.div>
        </AnimatePresence>
      </div>
    </div>
  )
}

export default HeroCarousel
