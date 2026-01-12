const SkeletonCard = () => {
  return (
    <div className="card skeleton-shimmer p-4">
      <div className="rounded-xl h-48 mb-4 skeleton" />
      <div className="h-4 w-3/4 mb-2 skeleton" />
      <div className="h-3 w-1/2 mb-4 skeleton" />
      <div className="flex items-center justify-between">
        <div className="h-4 w-20 skeleton" />
        <div className="h-8 w-16 rounded-md skeleton" />
      </div>
    </div>
  )
}

export default SkeletonCard
