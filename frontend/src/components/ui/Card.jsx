const Card = ({ children, className = '', hover = true, ...props }) => {
  const baseClasses = 'card p-6'
  const hoverClass = hover ? 'cursor-pointer' : ''
  
  return (
    <div className={`${baseClasses} ${hoverClass} ${className}`} {...props}>
      {children}
    </div>
  )
}

export default Card
