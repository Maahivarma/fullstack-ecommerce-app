import { useNavigate } from 'react-router-dom'
import Button from './Button'

const ErrorPage = ({ message = 'Something went wrong', statusCode = 500 }) => {
  const navigate = useNavigate()

  const errorMessages = {
    404: {
      title: 'Page Not Found',
      description: 'The page you are looking for does not exist.',
      icon: '🔍',
    },
    403: {
      title: 'Access Denied',
      description: 'You do not have permission to access this resource.',
      icon: '🚫',
    },
    500: {
      title: 'Server Error',
      description: message || 'An unexpected error occurred. Please try again later.',
      icon: '⚠️',
    },
  }

  const error = errorMessages[statusCode] || errorMessages[500]

  return (
    <div className="flex items-center justify-center min-h-screen">
      <div className="text-center animate-fade-in">
        <div className="text-6xl mb-4">{error.icon}</div>
        <h1 className="text-4xl font-bold text-gray-900 mb-2">{error.title}</h1>
        <p className="text-gray-600 mb-8 max-w-md mx-auto">{error.description}</p>
        <div className="flex justify-center space-x-4">
          <Button onClick={() => navigate(-1)} variant="outline">
            Go Back
          </Button>
          <Button onClick={() => navigate('/')} variant="primary">
            Go Home
          </Button>
        </div>
      </div>
    </div>
  )
}

export default ErrorPage
