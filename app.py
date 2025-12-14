from flask import Flask, render_template, request, jsonify, session, redirect
from datetime import datetime
import os
import random
from werkzeug.security import generate_password_hash, check_password_hash
from config import config
from models import db, Product, CartItem, Order, OrderItem, ChatMessage, User

app = Flask(__name__)

# Load configuration
app.config.from_object(config['development'])

# Initialize database
db.init_app(app)

# Ensure session ID exists
def get_session_id():
    if 'session_id' not in session:
        session['session_id'] = os.urandom(24).hex()
    return session['session_id']

@app.route('/')
def index():
    session_id = get_session_id()
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    session_id = get_session_id()
    product = Product.query.get_or_404(product_id)
    return render_template('product.html', product=product)

@app.route('/cart')
def cart():
    session_id = get_session_id()
    
    # Get cart items from database
    cart_items = CartItem.query.filter_by(session_id=session_id).all()
    
    # Calculate cart details
    cart_products = []
    total = 0
    for item in cart_items:
        if item.product:
            cart_product = {
                'id': item.product.id,
                'name': item.product.name,
                'price': item.product.price,
                'category': item.product.category,
                'image': item.product.image,
                'description': item.product.description,
                'quantity': item.quantity,
                'subtotal': item.product.price * item.quantity
            }
            cart_products.append(cart_product)
            total += cart_product['subtotal']
    
    return render_template('cart.html', cart_items=cart_products, total=total)

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    session_id = get_session_id()
    data = request.json
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    # Check if product exists
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # Check if product already in cart
    cart_item = CartItem.query.filter_by(
        session_id=session_id,
        product_id=product_id
    ).first()
    
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(
            session_id=session_id,
            product_id=product_id,
            quantity=quantity
        )
        db.session.add(cart_item)
    
    db.session.commit()
    
    cart_count = CartItem.query.filter_by(session_id=session_id).count()
    return jsonify({'success': True, 'message': 'Product added to cart', 'cart_count': cart_count})

@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    session_id = get_session_id()
    data = request.json
    product_id = data.get('product_id')
    
    cart_item = CartItem.query.filter_by(
        session_id=session_id,
        product_id=product_id
    ).first()
    
    if cart_item:
        db.session.delete(cart_item)
        db.session.commit()
    
    cart_count = CartItem.query.filter_by(session_id=session_id).count()
    return jsonify({'success': True, 'message': 'Product removed from cart', 'cart_count': cart_count})

@app.route('/api/cart/update', methods=['POST'])
def update_cart():
    session_id = get_session_id()
    data = request.json
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    cart_item = CartItem.query.filter_by(
        session_id=session_id,
        product_id=product_id
    ).first()
    
    if cart_item:
        if quantity <= 0:
            db.session.delete(cart_item)
        else:
            cart_item.quantity = quantity
        db.session.commit()
    
    cart_count = CartItem.query.filter_by(session_id=session_id).count()
    return jsonify({'success': True, 'cart_count': cart_count})

# Chatbot functionality
@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    session_id = get_session_id()
    data = request.json
    user_message = data.get('message', '').lower()
    
    # Simple rule-based chatbot
    response = generate_chatbot_response(user_message)
    
    # Note: Chatbot logging to database disabled for anonymous users
    # chat_logs table requires user_id which we don't have for anonymous sessions
    # To enable logging, implement user authentication first
    
    return jsonify({'response': response})

def generate_chatbot_response(message):
    """Generate chatbot response based on user message - Virat Kohli Style"""
    
    # Greetings
    if any(word in message for word in ['hello', 'hi', 'hey', 'good morning', 'good evening']):
        return random.choice([
            "Chak de! Welcome to Spark Telcore, champion! Let's make your shopping a winning innings! 🏏",
            "Namaste! King Kohli here! Ready to help you chase your shopping goals! 💪",
            "Arre bhai! What's up? Let's hit a six with your shopping today! 🔥",
            "Yo! Virat here! Let's dominate this shopping experience like I dominate the pitch! 👑"
        ])
    
    # Product queries
    elif any(word in message for word in ['product', 'item', 'sell', 'have', 'available']):
        return "Bro, we've got world-class electronics and accessories! Check the homepage - it's like a full stadium of options! Looking for something specific? Let me know! 🎯"
    
    # Price queries
    elif 'price' in message or 'cost' in message or 'how much' in message:
        return "Listen, prices range from ₹2,000 to ₹16,000 - all match-winning deals! Click any product for exact price. Want my recommendation? I never disappoint! 💯"
    
    # Shipping queries
    elif 'ship' in message or 'delivery' in message or 'shipping' in message:
        return "FREE shipping over ₹2000 - that's my PROMISE! Delivery in 3-5 days, or express option available. We deliver faster than my cover drives! 🚚💨"
    
    # Return/refund queries
    elif 'return' in message or 'refund' in message or 'exchange' in message:
        return "30-day return policy - no questions asked! Not satisfied? Return it! But trust me, you'll love our products. We believe in QUALITY! 💪"
    
    # Payment queries
    elif 'payment' in message or 'pay' in message or 'card' in message:
        return "All major cards, debit cards, PayPal - we accept everything! Fully secure, fully encrypted. Your money is safe like it's in the pavilion! 🔐"
    
    # Cart queries
    elif 'cart' in message or 'checkout' in message:
        return "Click the cart icon at the top! View your items, then proceed to checkout. It's as smooth as my straight drive! Let's finish this innings strong! 🛒"
    
    # Category queries
    elif 'electronics' in message:
        return "Electronics? That's my favorite! Headphones, smart watches, Bluetooth speakers - we have it ALL! Check the homepage and find your match-winner! ⚡"
    
    elif 'accessories' in message:
        return "Accessories for champions! Laptop bags, USB-C cables, phone cases - everything to complete your winning setup! 📱💼"
    
    # Help queries
    elif 'help' in message or 'support' in message or 'contact' in message:
        return "I'm ALWAYS here to help you, champ! Ask me about products, shipping, returns, payments - anything! For urgent help: support@sparktelcore.com. We've got your back! 💪"
    
    # Thank you
    elif 'thank' in message or 'thanks' in message:
        return random.choice([
            "Anytime, champ! Keep dominating! 🔥",
            "That's the SPIRIT! Come back whenever you need me! 💯",
            "My pleasure! Remember - NEVER give up on finding what you want! 👑",
            "You're welcome, boss! Stay aggressive in your shopping! 🏏"
        ])
    
    # Product Comparisons and Recommendations
    elif 'compare' in message or 'difference' in message or 'vs' in message or 'better' in message or 'recommend' in message or 'suggest' in message:
        return handle_product_comparison(message)
    
    # Goodbye
    elif any(word in message for word in ['bye', 'goodbye', 'see you', 'later']):
        return random.choice([
            "See you later, champion! Come back soon! 🏏",
            "Chalo bye! Remember - keep chasing your goals! 💪",
            "Later, boss! May your cart be always full of winners! 🛒"
        ])
    
    # Default response
    else:
        return "Bro, I can help with products, prices, shipping, returns, payments - ANYTHING! Just tell me what you need. Let's make this happen! 🔥"

def handle_product_comparison(message):
    """Handle product comparison queries"""
    
    # Laptop comparisons
    if 'laptop' in message:
        if 'student' in message or 'budget' in message or 'cheap' in message or 'affordable' in message:
            return "For students, I recommend the Student Laptop Basic (₹35,999) - it has Intel i3, 8GB RAM, perfect for assignments and video calls. If you need more power for multitasking, consider the Professional Laptop Elite (₹95,999) with i7 and 16GB RAM."
        elif 'professional' in message or 'work' in message or 'business' in message:
            return "For professionals, the Professional Laptop Elite (₹95,999) is ideal - Intel i7, 16GB RAM, 512GB SSD for heavy multitasking. The Gaming Laptop X (₹89,999) is also great if you need graphics performance."
        elif 'gaming' in message:
            return "For gaming, the Gaming Laptop X (₹89,999) is perfect with dedicated graphics. If budget is tight, the Professional Laptop Elite (₹95,999) can handle light gaming too."
        else:
            return "We have laptops for every need: Student Laptop Basic (₹35,999) for basic tasks, Professional Laptop Elite (₹95,999) for business use, and Gaming Laptop X (₹89,999) for gaming. What's your main use case?"
    
    # Smartphone comparisons
    elif 'phone' in message or 'smartphone' in message or 'mobile' in message:
        if 'budget' in message or 'cheap' in message or 'affordable' in message:
            return "For budget-conscious buyers, the Budget Smartphone 5G (₹12,999) offers great value with 5G connectivity and 5000mAh battery. Perfect for first-time users or basic needs."
        elif 'camera' in message or 'photography' in message:
            return "For photography, the Smartphone Pro (₹15,999) has a 108MP camera. For even better performance, the Mid-Range Smartphone Pro (₹28,999) has a 48MP triple camera with more features."
        elif 'premium' in message or 'best' in message or 'flagship' in message:
            return "Our premium option is the Smartphone Ultra (₹45,999) with top specs and AMOLED display. The Mid-Range Smartphone Pro (₹28,999) offers excellent value with balanced performance."
        else:
            return "We have smartphones for every budget: Budget 5G (₹12,999), Smartphone Pro (₹15,999), Mid-Range Pro (₹28,999), and premium Smartphone Ultra (₹45,999). What's your priority - camera, battery, or overall performance?"
    
    # Headphones/Earbuds comparisons
    elif 'headphone' in message or 'earbud' in message or 'earphone' in message:
        if 'budget' in message or 'cheap' in message or 'affordable' in message:
            return "For budget-friendly audio, the Budget Wireless Earbuds (₹1,499) offer 6-hour battery and basic noise cancellation - perfect for daily commute."
        elif 'premium' in message or 'best' in message or 'quality' in message:
            return "For premium audio quality, the Premium ANC Headphones (₹8,999) feature active noise cancellation, 30-hour battery, and exceptional sound. Worth it for audiophiles!"
        elif 'noise' in message or 'anc' in message:
            return "For noise cancellation, the Premium ANC Headphones (₹8,999) have advanced active noise cancellation. The Budget Earbuds (₹1,499) have basic noise cancellation only."
        else:
            return "Choose Budget Wireless Earbuds (₹1,499) for casual listening or Premium ANC Headphones (₹8,999) for professional-grade audio quality. What's more important - price or sound quality?"
    
    # Smartwatch comparisons
    elif 'watch' in message or 'smartwatch' in message or 'fitness' in message:
        if 'fitness' in message or 'exercise' in message or 'workout' in message:
            return "For fitness tracking, the Fitness Tracker Watch (₹3,999) has heart rate monitor, step counter, and 7-day battery - great for gym enthusiasts on a budget."
        elif 'premium' in message or 'features' in message or 'advanced' in message:
            return "For advanced features, the Premium Smart Watch Pro (₹34,999) has GPS, ECG, blood oxygen monitoring, and app support. The Smartwatch Series 5 (₹24,999) is also feature-rich."
        else:
            return "Fitness Tracker Watch (₹3,999) for basic health tracking, or Premium Smart Watch Pro (₹34,999) for comprehensive health monitoring with GPS and apps. What features do you need?"
    
    # Tablet comparisons
    elif 'tablet' in message:
        if 'professional' in message or 'creative' in message or 'drawing' in message or 'design' in message:
            return "For creative work, the Professional Tablet Pro 12\" (₹48,999) has stylus support, keyboard compatibility, and 2K display - perfect for artists and designers."
        elif 'budget' in message or 'basic' in message or 'reading' in message:
            return "For basic use and entertainment, the Basic Tablet 10\" (₹14,999) is great for reading, browsing, and light tasks with 8-hour battery life."
        else:
            return "Choose Basic Tablet 10\" (₹14,999) for entertainment and reading, or Professional Tablet Pro 12\" (₹48,999) for creative work with stylus support. What will you use it for?"
    
    # General recommendation
    elif 'budget' in message or 'cheap' in message or 'affordable' in message:
        return "Looking for budget-friendly options? Check out: Budget Wireless Earbuds (₹1,499), Bluetooth Speaker (₹2,299), Fitness Tracker Watch (₹3,999), or Budget Smartphone 5G (₹12,999). All great value!"
    
    elif 'premium' in message or 'best' in message or 'expensive' in message:
        return "Our premium collection includes: Gaming Laptop X (₹89,999), Professional Laptop Elite (₹95,999), DSLR Camera (₹54,999), and Smartphone Ultra (₹45,999). Top quality products!"
    
    else:
        return "I can help you compare products! Just tell me what you're looking for - laptops, smartphones, headphones, smartwatches, or tablets. I'll recommend the best option based on your needs and budget."

# Authentication routes
@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and check_password_hash(user.password, password):
        session['user_id'] = user.id
        session['username'] = user.username
        return jsonify({'success': True, 'message': 'Login successful'})
    else:
        return jsonify({'success': False, 'message': 'Invalid username or password'}), 401

@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # Check if username already exists
    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        return jsonify({'success': False, 'message': 'Username already exists'}), 400
    
    # Create new user
    hashed_password = generate_password_hash(password)
    new_user = User(username=username, password=hashed_password)
    
    try:
        db.session.add(new_user)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Registration successful'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': 'Registration failed'}), 500

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.pop('user_id', None)
    session.pop('username', None)
    session.pop('is_admin', None)
    return jsonify({'success': True, 'message': 'Logged out successfully'})

# Admin routes
@app.route('/admin/login')
def admin_login_page():
    return render_template('admin_login.html')

@app.route('/api/admin/login', methods=['POST'])
def api_admin_login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and check_password_hash(user.password, password) and user.is_admin:
        session['user_id'] = user.id
        session['username'] = user.username
        session['is_admin'] = True
        return jsonify({'success': True, 'message': 'Admin login successful'})
    else:
        return jsonify({'success': False, 'message': 'Access denied. Invalid credentials or insufficient privileges.'}), 403

@app.route('/admin/dashboard')
def admin_dashboard():
    # Check if user is admin
    if not session.get('is_admin'):
        return redirect('/admin/login')
    
    products = Product.query.all()
    users = User.query.all()
    orders = Order.query.order_by(Order.purchase_date.desc()).all()
    users_count = len(users)
    orders_count = len(orders)
    
    return render_template('admin_dashboard.html', 
                          products=products, 
                          users=users,
                          orders=orders,
                          users_count=users_count,
                          orders_count=orders_count)

@app.route('/api/admin/product', methods=['POST'])
def api_add_product():
    # Check admin privileges
    if not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    data = request.json
    
    try:
        new_product = Product(
            name=data.get('name'),
            description=data.get('description'),
            price=data.get('price'),
            category=data.get('category'),
            image=data.get('image'),
            stock=data.get('stock', 100),
            created_at=datetime.utcnow()
        )
        
        db.session.add(new_product)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Product added successfully', 'product_id': new_product.id})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/product/<int:product_id>', methods=['GET'])
def api_get_product(product_id):
    # Check admin privileges
    if not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@app.route('/api/admin/product/<int:product_id>', methods=['PUT'])
def api_update_product(product_id):
    # Check admin privileges
    if not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    data = request.json
    
    try:
        product.name = data.get('name', product.name)
        product.description = data.get('description', product.description)
        product.price = data.get('price', product.price)
        product.category = data.get('category', product.category)
        product.image = data.get('image', product.image)
        product.stock = data.get('stock', product.stock)
        
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Product updated successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/product/<int:product_id>', methods=['DELETE'])
def api_delete_product(product_id):
    # Check admin privileges
    if not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    
    try:
        db.session.delete(product)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Product deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/user/<int:user_id>', methods=['DELETE'])
def api_delete_user(user_id):
    # Check admin privileges
    if not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    user = User.query.get_or_404(user_id)
    
    # Prevent deleting admin users
    if user.is_admin:
        return jsonify({'success': False, 'message': 'Cannot delete admin users'}), 403
    
    try:
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'User deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Checkout and Order Placement
@app.route('/api/checkout', methods=['POST'])
def api_checkout():
    session_id = get_session_id()
    data = request.json
    username = data.get('username', 'Guest')
    
    # Get cart items
    cart_items = CartItem.query.filter_by(session_id=session_id).all()
    
    if not cart_items:
        return jsonify({'success': False, 'message': 'Cart is empty'}), 400
    
    try:
        order_ids = []
        total_amount = 0
        
        # Create orders for each cart item
        for item in cart_items:
            product = Product.query.get(item.product_id)
            if product:
                item_total = float(product.price) * item.quantity
                total_amount += item_total
                
                # Create order record
                new_order = Order(
                    username=username,
                    product_name=product.name,
                    quantity=item.quantity,
                    total_price=item_total,
                    purchase_date=datetime.utcnow()
                )
                db.session.add(new_order)
                db.session.flush()  # Get the order ID
                order_ids.append(new_order.id)
        
        # Add shipping cost if applicable
        if total_amount < 2000:
            total_amount += 99
        
        # Add tax (18%)
        total_amount += total_amount * 0.18
        
        # Clear cart after successful order
        for item in cart_items:
            db.session.delete(item)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Order placed successfully',
            'order_ids': order_ids,
            'total': total_amount
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
