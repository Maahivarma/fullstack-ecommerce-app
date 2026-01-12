# Contributing to E-Commerce Application

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## Getting Started

1. **Fork the repository**
2. **Clone your fork**:
   ```bash
   git clone https://github.com/yourusername/fullstack-ecommerce-app.git
   cd fullstack-ecommerce-app
   ```

3. **Create a branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **Set up development environment**:
   - Follow the setup instructions in README.md
   - Install dependencies for both backend and frontend
   - Set up environment variables

## Development Guidelines

### Backend (Python/FastAPI)

- **Code Style**: Follow PEP 8
- **Type Hints**: Use type hints for all functions
- **Docstrings**: Add docstrings to all functions and classes
- **Testing**: Write tests for new features
- **Error Handling**: Use custom exceptions from `app.core.exceptions`

Example:
```python
def my_function(param: str) -> dict:
    """
    Brief description of the function.
    
    Args:
        param: Description of parameter
        
    Returns:
        Description of return value
    """
    pass
```

### Frontend (React)

- **Code Style**: Follow ESLint rules
- **Components**: Use functional components with hooks
- **Naming**: Use PascalCase for components, camelCase for functions
- **Props**: Define PropTypes or use TypeScript
- **State**: Use Context API for global state

Example:
```jsx
const MyComponent = ({ prop1, prop2 }) => {
  // Component logic
  return <div>{prop1}</div>
}
```

## Commit Messages

Use clear, descriptive commit messages:

```
feat: Add product search functionality
fix: Resolve cart quantity update bug
docs: Update API documentation
style: Format code with black
refactor: Simplify authentication logic
test: Add tests for order service
chore: Update dependencies
```

## Pull Request Process

1. **Update Documentation**:
   - Update README.md if needed
   - Add comments to code
   - Update API documentation

2. **Test Your Changes**:
   - Test locally
   - Ensure all tests pass
   - Check for linting errors

3. **Create Pull Request**:
   - Use a clear title
   - Describe changes in detail
   - Reference related issues
   - Add screenshots for UI changes

4. **PR Template**:
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Breaking change
   - [ ] Documentation update
   
   ## Testing
   How to test the changes
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Comments added
   - [ ] Documentation updated
   - [ ] No new warnings
   ```

## Project Structure

### Backend
- `app/models/` - Database models
- `app/schemas/` - Pydantic schemas
- `app/routers/` - API endpoints
- `app/services/` - Business logic
- `app/core/` - Configuration and utilities

### Frontend
- `src/components/` - Reusable components
- `src/pages/` - Page components
- `src/contexts/` - Context providers
- `src/services/` - API services
- `src/utils/` - Utility functions

## Testing

### Backend
```bash
# Run tests
pytest

# With coverage
pytest --cov=app
```

### Frontend
```bash
# Run tests
npm test

# Run linter
npm run lint
```

## Code Review

- All PRs require review
- Address review comments promptly
- Be open to feedback
- Ask questions if unclear

## Reporting Issues

Use GitHub Issues to report bugs or suggest features:

1. **Check existing issues** first
2. **Use clear title** and description
3. **Include steps to reproduce** (for bugs)
4. **Add screenshots** if applicable
5. **Specify environment** (OS, versions, etc.)

## Feature Requests

- Describe the feature clearly
- Explain the use case
- Consider implementation approach
- Discuss with maintainers first

## Questions?

- Open a GitHub Discussion
- Check existing documentation
- Review code comments

Thank you for contributing! 🎉
