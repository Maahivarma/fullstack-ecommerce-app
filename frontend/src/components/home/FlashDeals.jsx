import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import Button from '../ui/Button'

const flashProducts = [
  {
    title: 'Noise Cancelling Headphones',
    price: 149.99,
    discount: 35,
    image: 'https://images.unsplash.com/photo-1518444028785-8fbcd101ebb9?auto=format&fit=crop&w=800&q=80',
  },
  {
    title: 'Smartwatch Series 7',
    price: 189.0,
    discount: 45,
    image: 'https://images.unsplash.com/photo-1519744792095-2f2205e87b6f?auto=format&fit=crop&w=800&q=80',
  },
  {
    title: 'Gaming Laptop RTX',
    price: 1099.0,
    discount: 28,
    image: 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80',
  },
  {
    title: 'Air Purifier Pro',
    price: 249.0,
    discount: 32,
    image: 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80',
  },
]

const targetTime = () => {
  const now = new Date()
  const next = new Date()
  next.setHours(now.getHours() + 6)
  return next
}

const FlashDeals = () => {
  const [endsAt] = useState(targetTime)
  const [remaining, setRemaining] = useState('00:00:00')

  useEffect(() => {
    const tick = () => {
      const diff = endsAt.getTime() - new Date().getTime()
      if (diff <= 0) {
        setRemaining('00:00:00')
        return
      }
      const h = Math.floor(diff / 1000 / 3600)
      const m = Math.floor((diff / 1000 / 60) % 60)
      const s = Math.floor((diff / 1000) % 60)
      setRemaining(
        `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
      )
    }
    tick()
    const id = setInterval(tick, 1000)
    return () => clearInterval(id)
  }, [endsAt])

  return (
    <section className="rounded-3xl overflow-hidden bg-gradient-to-r from-amber-400 via-flamingo-500 to-primary-600 text-white shadow-card">
      <div className="p-6 md:p-8 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wide text-white/80">Flash Deals</p>
          <h3 className="text-2xl md:text-3xl font-black mt-1">Steals for the next few hours</h3>
          <p className="text-white/85 mt-2">Grab the hottest prices before they disappear.</p>
        </div>
        <div className="flex items-center gap-2 bg-white/15 px-4 py-2 rounded-full border border-white/20 backdrop-blur">
          <span className="text-sm font-semibold">Ends in</span>
          <div className="px-3 py-1 bg-black/20 rounded-full font-mono text-lg">{remaining}</div>
        </div>
      </div>
      <div className="px-6 pb-6">
        <div className="flex gap-4 overflow-x-auto pb-2 no-scrollbar">
          {flashProducts.map((item, idx) => (
            <motion.div
              key={item.title}
              initial={{ opacity: 0, y: 10 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: idx * 0.05 }}
              className="min-w-[220px] bg-white text-gray-900 rounded-2xl shadow-hover overflow-hidden floating"
            >
              <div className="relative h-40 bg-gray-50">
                <img src={item.image} alt={item.title} className="w-full h-full object-cover" />
                <span className="absolute top-2 left-2 bg-amber-500 text-white text-xs font-bold px-2 py-1 rounded-full shadow">
                  {item.discount}% OFF
                </span>
              </div>
              <div className="p-4 space-y-2">
                <p className="font-semibold line-clamp-2">{item.title}</p>
                <div className="flex items-center justify-between">
                  <p className="text-lg font-bold text-primary-600">${item.price}</p>
                  <Button className="text-sm px-3 py-1.5">Add</Button>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}

export default FlashDeals
