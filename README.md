# Clothing Shop API

A professional clothing shop API built with FastAPI and SQLite, following clean architecture principles with user authentication, shopping cart, and real-time features.

## Features

- **User Management**: Registration, authentication with JWT tokens, rate-limited for security
- **Product Catalog**: Different sections for clothing categories and types with image support and lazy loading
- **Search Functionality**: Search products by name or type
- **Product Reviews**: Users can leave ratings and comments on products
- **Shopping Cart**: Add, view, and remove items from cart
- **Order Management**: Create and track orders with price calculations
- **Personalized Recommendations**: AI-powered suggestions based on user behavior
- **Real-time Notifications**: WebSocket support for live updates
- **User Behavior Tracking**: Record views, favorites, and purchases
- **Sale Pricing**: Support for discounted items
- **Web Frontend**: Complete responsive web application with modern UI, password strength checker, and loading indicators
- **Security**: Rate limiting on auth endpoints, input validation, bcrypt password hashing
- **Performance**: Paginated API responses, lazy-loaded images, database indexes

## Installation

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate the environment: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and configure your settings
6. Run the application: `uvicorn app.main:app --reload`

## Running the Application

Apply database migrations before starting the backend:

```bash
python -m alembic upgrade head
```

### Run Both Frontend and Backend Together

```bash
python start.py
```

This will start the backend on `http://localhost:8000` and the frontend on `http://localhost:3000`.

### Backend API Only

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend Web Application Only

```bash
cd frontend
python -m http.server 3000
```

Then open `http://localhost:3000` in your browser.

**Note:** For production, serve the frontend with a proper web server (e.g., Nginx) and enable HTTPS.

## Environment Configuration

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./clothing_shop.db
DEBUG=True
APP_TITLE=Clothing Shop API
APP_DESCRIPTION=A professional clothing shop API with clean architecture
```

## API Endpoints

### Authentication

- `POST /api/v1/register` - User registration
- `POST /api/v1/token` - User login (returns JWT token)

### Categories

- `POST /api/v1/categories/` - Create a category
- `GET /api/v1/categories/` - List all categories
- `GET /api/v1/categories/{id}` - Get a specific category

### Products

- `POST /api/v1/clothing/` - Create a clothing item
- `GET /api/v1/clothing/?skip=0&limit=100` - List all clothing items (paginated)
- `GET /api/v1/clothing/category/{category_id}` - List clothing by category
- `GET /api/v1/clothing/{id}` - Get a specific clothing item
- `GET /api/v1/clothing/search/` - Search clothing by name or type

### Shopping Cart (Protected)

- `POST /api/v1/cart/` - Add item to cart
- `GET /api/v1/cart/` - View cart items
- `DELETE /api/v1/cart/{cart_id}` - Remove item from cart

### Orders (Protected)

- `POST /api/v1/orders/` - Create an order
- `GET /api/v1/orders/` - List user orders
- `GET /api/v1/orders/{order_id}` - Get specific order

### Recommendations (Protected)

- `GET /api/v1/recommendations/` - Get personalized recommendations

### User Actions (Protected)

- `POST /api/v1/choices/` - Record user interaction (view, favorite, purchase)

### Real-time

- `WebSocket /ws/{user_id}` - Real-time notifications

### Reviews (Protected)

- `POST /api/v1/reviews/` - Create a product review
- `GET /api/v1/reviews/clothing/{clothing_id}` - Get reviews for a product
- `GET /api/v1/reviews/user/` - Get user's reviews

## Security Features

- **Rate Limiting**: Auth endpoints limited to 5 registrations/minute and 10 logins/minute
- **Password Security**: Bcrypt hashing with 72-byte limit, strength validation on frontend
- **JWT Authentication**: Secure token-based auth with configurable expiration
- **Input Validation**: Pydantic schemas for all API inputs
- **CORS Protection**: Configured origins for frontend access
- **Logging**: Comprehensive logging for security events

## Frontend Web Application

The project includes a complete responsive web frontend built with vanilla HTML, CSS, and JavaScript.

### Features

- **User Authentication**: Register and login with JWT tokens, password strength checker
- **Product Browsing**: View all products with category filtering, search, and lazy-loaded images
- **Product Images**: Display product images with fallback to icons
- **Shopping Cart**: Add/remove items, view cart total
- **Order Management**: Place orders and track order history
- **Product Reviews**: Leave ratings and comments on products
- **Personalized Recommendations**: AI-powered product suggestions
- **Real-time Updates**: WebSocket integration for live notifications
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Loading Indicators**: Spinners for async operations
- **Error Handling**: User-friendly error messages

### Frontend Structure

```
frontend/
├── index.html          # Main HTML structure
├── css/
│   └── styles.css      # Complete responsive styling
└── js/
    ├── app.js          # Core application logic and API integration
    ├── auth.js         # Authentication functions
    ├── products.js     # Product browsing and filtering
    ├── cart.js         # Shopping cart functionality
    ├── orders.js       # Order management
    ├── websocket.js    # Real-time WebSocket features
    └── recommendations.js # Personalized recommendations
```

## API Authentication

Protected endpoints require a JWT token in the Authorization header:

```http
Authorization: Bearer <your_jwt_token>
```

## Database

Uses SQLite database (`clothing_shop.db`) with SQLAlchemy ORM. The database is automatically created on startup.

### Migrations

Database schema changes are managed with Alembic:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Downgrade if needed
alembic downgrade -1
```

## Development

- API documentation available at `http://localhost:8000/docs`
- Interactive API docs at `http://localhost:8000/redoc`
- WebSocket testing at `ws://localhost:8000/ws/{user_id}`

## Architecture

- **Clean Architecture**: Separated models, schemas, services, and routers
- **Dependency Injection**: FastAPI's built-in DI for database sessions and authentication
- **Async Support**: WebSocket integration for real-time features
- **Type Safety**: Full Pydantic model validation

## Security

- JWT-based authentication
- Password hashing with bcrypt
- Environment-based configuration
- Input validation and sanitization

## Technologies Used

- **FastAPI**: Modern async web framework
- **SQLAlchemy**: ORM for database operations
- **Alembic**: Database migration tool
- **Pydantic**: Data validation and serialization
- **python-jose**: JWT token handling
- **passlib**: Password hashing
- **pytest**: Testing framework
- **httpx**: HTTP client for testing
- **python-dotenv**: Environment configuration