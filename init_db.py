"""
Database initialization script
Run this script to create database tables and populate with sample data
"""

from app import app, db
from models import Product, User, CartItem, Order, OrderItem, ChatMessage

def init_database():
    """Initialize database with tables and sample data"""
    
    with app.app_context():
        # Drop all tables (use with caution in production!)
        print("Dropping existing tables...")
        db.drop_all()
        
        # Create all tables
        print("Creating tables...")
        db.create_all()
        
        # Check if products already exist
        if Product.query.count() == 0:
            print("Adding sample products...")
            
            # Sample products with proper Indian pricing
            products = [
                Product(
                    name='Wireless Headphones',
                    price=6499.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/8B5CF6/FFF?text=Wireless+Headphones&font=roboto',
                    description='High-quality wireless headphones with noise cancellation'
                ),
                Product(
                    name='Smart Watch',
                    price=15999.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/3B82F6/FFF?text=Smart+Watch&font=roboto',
                    description='Feature-rich smartwatch with fitness tracking'
                ),
                Product(
                    name='Laptop Backpack',
                    price=3999.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/10B981/FFF?text=Laptop+Backpack&font=roboto',
                    description='Durable laptop backpack with multiple compartments'
                ),
                Product(
                    name='USB-C Cable',
                    price=1599.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/F59E0B/FFF?text=USB-C+Cable&font=roboto',
                    description='Fast charging USB-C cable, 6ft length'
                ),
                Product(
                    name='Bluetooth Speaker',
                    price=4799.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/EF4444/FFF?text=Bluetooth+Speaker&font=roboto',
                    description='Portable Bluetooth speaker with 12-hour battery life'
                ),
                Product(
                    name='Phone Case',
                    price=1999.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/EC4899/FFF?text=Phone+Case&font=roboto',
                    description='Shockproof phone case with elegant design'
                ),
                Product(
                    name='Wireless Mouse',
                    price=2799.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/6366F1/FFF?text=Wireless+Mouse&font=roboto',
                    description='Ergonomic wireless mouse with precision tracking'
                ),
                Product(
                    name='Mechanical Keyboard',
                    price=10499.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/8B5CF6/FFF?text=Mechanical+Keyboard&font=roboto',
                    description='RGB mechanical keyboard with customizable keys'
                ),
                Product(
                    name='Wireless Earbuds',
                    price=8999.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/14B8A6/FFF?text=Wireless+Earbuds&font=roboto',
                    description='True wireless earbuds with charging case'
                ),
                Product(
                    name='Power Bank 20000mAh',
                    price=2499.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/F97316/FFF?text=Power+Bank&font=roboto',
                    description='High-capacity power bank for all devices'
                ),
                Product(
                    name='Gaming Mouse Pad',
                    price=899.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/06B6D4/FFF?text=Gaming+Mouse+Pad&font=roboto',
                    description='Large RGB gaming mouse pad with smooth surface'
                ),
                Product(
                    name='Webcam HD 1080p',
                    price=5499.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/84CC16/FFF?text=Webcam+HD&font=roboto',
                    description='Full HD webcam with auto-focus and microphone'
                ),
                Product(
                    name='Phone Stand',
                    price=599.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/EAB308/FFF?text=Phone+Stand&font=roboto',
                    description='Adjustable phone stand for desk or bedside'
                ),
                Product(
                    name='Laptop Cooling Pad',
                    price=1899.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/A855F7/FFF?text=Cooling+Pad&font=roboto',
                    description='Laptop cooling pad with dual fans'
                ),
                Product(
                    name='USB Hub 7-Port',
                    price=1299.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/F43F5E/FFF?text=USB+Hub&font=roboto',
                    description='7-port USB 3.0 hub with power adapter'
                ),
                Product(
                    name='Screen Cleaner Kit',
                    price=499.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/22D3EE/FFF?text=Screen+Cleaner&font=roboto',
                    description='Professional screen cleaning kit for all devices'
                ),
                Product(
                    name='Cable Organizer Set',
                    price=699.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/34D399/FFF?text=Cable+Organizer&font=roboto',
                    description='Cable management organizer set of 10 pieces'
                ),
                Product(
                    name='Portable SSD 1TB',
                    price=9999.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/FB923C/FFF?text=Portable+SSD&font=roboto',
                    description='Ultra-fast portable SSD with USB-C connection'
                ),
                Product(
                    name='Smart LED Bulb',
                    price=1299.00,
                    category='Electronics',
                    image='https://placehold.co/400x400/A78BFA/FFF?text=Smart+LED+Bulb&font=roboto',
                    description='WiFi smart LED bulb with color changing'
                ),
                Product(
                    name='Desk Lamp LED',
                    price=2299.00,
                    category='Accessories',
                    image='https://placehold.co/400x400/4ADE80/FFF?text=Desk+Lamp&font=roboto',
                    description='Adjustable LED desk lamp with touch control'
                )
            ]
            
            # Add products to database
            for product in products:
                db.session.add(product)
            
            # Commit changes
            db.session.commit()
            print(f"Added {len(products)} products to database!")
        else:
            print("Products already exist in database.")
        
        print("\nDatabase initialization complete!")
        print(f"Total products: {Product.query.count()}")
        
        # Display all products
        print("\n=== Products in Database ===")
        for product in Product.query.all():
            print(f"ID: {product.id} | {product.name} | ${product.price}")

if __name__ == '__main__':
    print("=" * 50)
    print("E-Commerce Database Initialization")
    print("=" * 50)
    
    try:
        init_database()
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure:")
        print("1. MySQL server is running")
        print("2. Database 'ecommerce_db' exists")
        print("3. Database credentials in config.py are correct")
        print("\nTo create the database, run in MySQL:")
        print("   CREATE DATABASE ecommerce_db;")
