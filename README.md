# ShopEase - E-Commerce Website with AI Chatbot

A modern, responsive e-commerce website built with Python Flask, featuring an intelligent chatbot assistant to help customers with their shopping experience.

## Features

### 🛍️ E-Commerce Functionality
- **Product Catalog**: Browse a variety of products with high-quality images
- **Category Filtering**: Filter products by categories (Electronics, Accessories)
- **Product Details**: View detailed information about each product
- **Shopping Cart**: Add, remove, and update product quantities
- **Cart Management**: Real-time cart updates with session persistence
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

### 🤖 AI Chatbot Assistant
- **Interactive Chat Interface**: Modern floating chatbot widget
- **Intelligent Responses**: Answers queries about products, shipping, returns, and more
- **Context-Aware**: Understands various customer questions and provides relevant information
- **Real-time Communication**: Instant responses to customer inquiries

### 🎨 Modern UI/UX
- Clean and intuitive interface
- Smooth animations and transitions
- Beautiful gradient hero section
- Product cards with hover effects
- Mobile-responsive navigation
- Professional footer with social links

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles
- **Icons**: Font Awesome 6
- **Images**: Unsplash API (placeholder images)

## Project Structure

```
spark_rebuild/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navbar, footer, chatbot
│   ├── index.html             # Homepage with product listings
│   ├── product.html           # Product detail page
│   └── cart.html              # Shopping cart page
│
└── static/                     # Static files
    ├── css/
    │   └── style.css          # Main stylesheet
    └── js/
        └── main.js            # JavaScript functionality
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd spark_rebuild
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Open your browser and visit**
   ```
   http://localhost:5000
   ```

## Usage Guide

### Shopping
1. Browse products on the homepage
2. Use category filters to narrow down your search
3. Click "View Details" to see more information about a product
4. Click "Add to Cart" to add products to your shopping cart
5. View your cart by clicking the cart icon in the navigation bar
6. Update quantities or remove items as needed
7. Proceed to checkout when ready

### Chatbot
1. Click the floating chat icon in the bottom-right corner
2. Type your question or message
3. Press Enter or click the send button
4. The chatbot will respond with helpful information

### Chatbot Capabilities
The chatbot can help with:
- Product information and recommendations
- Pricing inquiries
- Shipping and delivery information
- Return and refund policies
- Payment methods
- General customer support

## Customization

### Adding Products
Edit the `PRODUCTS` list in `app.py`:
```python
PRODUCTS = [
    {
        'id': 1,
        'name': 'Product Name',
        'price': 99.99,
        'category': 'Category',
        'image': 'image-url',
        'description': 'Product description'
    },
    # Add more products...
]
```

### Styling
- Modify colors and theme in `static/css/style.css`
- Update CSS variables in the `:root` section for quick theme changes

### Chatbot Responses
- Enhance chatbot intelligence in the `generate_chatbot_response()` function in `app.py`
- Add more keywords and response patterns

## Features in Detail

### Session Management
- Shopping cart data is stored in Flask sessions
- Cart persists across page reloads
- Secure session handling with secret key

### Responsive Design
- Mobile-first approach
- Breakpoints at 768px and 480px
- Touch-friendly interface for mobile devices

### API Endpoints
- `POST /api/cart/add` - Add product to cart
- `POST /api/cart/remove` - Remove product from cart
- `POST /api/cart/update` - Update product quantity
- `POST /api/chatbot` - Send message to chatbot

## Future Enhancements

- [ ] User authentication and login
- [ ] Payment gateway integration
- [ ] Order history and tracking
- [ ] Product reviews and ratings
- [ ] Advanced search functionality
- [ ] Wishlist feature
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Advanced AI chatbot with NLP

## Security Notes

⚠️ **Important**: Before deploying to production:
1. Change the `app.secret_key` in `app.py` to a secure random string
2. Set `debug=False` in the Flask app configuration
3. Use environment variables for sensitive data
4. Implement proper authentication and authorization
5. Add HTTPS/SSL certificate
6. Implement CSRF protection
7. Add input validation and sanitization

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Opera

## License

This project is open-source and available for educational and commercial use.

## Support

For questions or issues, please contact: support@sparktelcore.com

## Credits

- Images from [Unsplash](https://unsplash.com)
- Icons from [Font Awesome](https://fontawesome.com)
- Built with [Flask](https://flask.palletsprojects.com/)

---

**Happy Shopping! 🛒**
