# Clothing Shop Frontend

A modern, responsive web frontend for the Clothing Shop API built with vanilla HTML, CSS, and JavaScript.

## Features

- **User Authentication**: Register with first name, last name, email, username, and password; login with username and password using JWT tokens
- **Product Browsing**: View all products with category filtering
- **Shopping Cart**: Add/remove items, view cart total
- **Order Management**: Place orders and track order history
- **Personalized Recommendations**: AI-powered product recommendations
- **Real-time Updates**: WebSocket integration for live notifications
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## Project Structure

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

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js (optional, for development)

### Backend Setup

1. Navigate to the project root directory
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI backend server:
   ```bash
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Serve the frontend files using Python's built-in server:
   ```bash
   python -m http.server 3000
   ```
3. Open your browser and go to `http://localhost:3000`

## API Integration

The frontend communicates with the backend API at `http://localhost:8000/api/v1/`. All API calls include proper authentication headers when a user is logged in.

### Key API Endpoints Used

- `POST /register` - User registration
- `POST /token` - User login (OAuth2)
- `GET /clothing/` - Get all products
- `GET /categories/` - Get product categories
- `POST /cart/` - Add item to cart
- `GET /cart/` - Get cart items
- `DELETE /cart/{id}` - Remove item from cart
- `POST /orders/` - Place order
- `GET /orders/` - Get user orders
- `GET /recommendations/` - Get personalized recommendations
- `WebSocket /ws/notifications/{user_id}` - Real-time notifications

## Features Overview

### Authentication
- Secure JWT-based authentication
- Persistent login state using localStorage
- Automatic token refresh handling

### Product Management
- Grid layout with product cards
- Category filtering
- Search functionality (expandable)
- Product details modal
- Stock status indicators

### Shopping Cart
- Add/remove items
- Real-time cart count updates
- Total price calculation
- Persistent cart state

### Order System
- One-click checkout from cart
- Order history tracking
- Order status updates
- Order details view

### Recommendations
- Personalized product suggestions
- Based on user browsing behavior
- Real-time recommendation updates

### Real-time Features
- WebSocket connection for live updates
- Order status notifications
- New recommendation alerts
- Connection status indicators

## Browser Support

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## Development

### Code Style
- ES6+ JavaScript with modern syntax
- Modular architecture with separate files for each feature
- Consistent error handling and user feedback
- Responsive CSS with mobile-first approach

### Adding New Features
1. Create a new JavaScript module in `js/` directory
2. Add corresponding HTML sections to `index.html`
3. Include the script in the HTML file
4. Update navigation and routing in `app.js`

### API Error Handling
All API calls include comprehensive error handling with user-friendly toast notifications. Network errors, authentication failures, and validation errors are all properly handled.

## Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure the backend is running on the correct port and CORS is properly configured
2. **Authentication Issues**: Check that JWT tokens are being stored and sent correctly
3. **WebSocket Connection**: Verify the WebSocket URL matches the backend configuration
4. **API 404 Errors**: Ensure all API endpoints match the backend implementation

### Debug Mode
Open browser developer tools (F12) to view console logs and network requests for debugging.

## Contributing

1. Follow the existing code structure and naming conventions
2. Add proper error handling for all new features
3. Test on multiple browsers and screen sizes
4. Update this README for any new features

## License

This project is part of the Clothing Shop application. See the main project README for licensing information.