"""
Add more products for comparison
"""

from app import app, db
from models import Product
from datetime import datetime

def add_comparison_products():
    """Add products with variations for chatbot comparison"""
    
    with app.app_context():
        print("=" * 70)
        print("Adding Products for Comparison")
        print("=" * 70)
        
        # New products with specifications in descriptions
        new_products = [
            # Headphones - Budget vs Premium
            Product(
                name='Budget Wireless Earbuds',
                description='Affordable wireless earbuds with 6-hour battery life, basic noise cancellation, and comfortable fit. Perfect for daily commute and casual listening.',
                price=1499.00,
                category='Audio',
                image='https://m.media-amazon.com/images/I/61GUahwR2EL._SL1100_.jpg',
                created_at=datetime.utcnow()
            ),
            Product(
                name='Premium ANC Headphones',
                description='High-end over-ear headphones with active noise cancellation, 30-hour battery, premium sound quality, and comfort padding. Ideal for audiophiles and professionals.',
                price=8999.00,
                category='Audio',
                image='https://m.media-amazon.com/images/I/61GUahwR2EL._SL1100_.jpg',
                created_at=datetime.utcnow()
            ),
            
            # Smartphones - Budget vs Mid vs Premium
            Product(
                name='Budget Smartphone 5G',
                description='Entry-level 5G smartphone with 6.5" display, 4GB RAM, 64GB storage, 5000mAh battery, dual camera. Great for basic usage and first-time smartphone users.',
                price=12999.00,
                category='Mobile',
                image='https://m.media-amazon.com/images/I/71qWb6v6GAL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
            Product(
                name='Mid-Range Smartphone Pro',
                description='Balanced performance with 6.7" AMOLED display, 8GB RAM, 128GB storage, 48MP triple camera, fast charging. Perfect for everyday power users.',
                price=28999.00,
                category='Mobile',
                image='https://m.media-amazon.com/images/I/71qWb6v6GAL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
            
            # Laptops - Student vs Professional vs Gaming
            Product(
                name='Student Laptop Basic',
                description='Lightweight laptop with Intel i3, 8GB RAM, 256GB SSD, 14" display. Perfect for students doing assignments, browsing, and video calls.',
                price=35999.00,
                category='Laptop',
                image='https://m.media-amazon.com/images/I/81pPKd-2+ZL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
            Product(
                name='Professional Laptop Elite',
                description='Business-grade laptop with Intel i7, 16GB RAM, 512GB SSD, 15.6" Full HD display. Ideal for professionals doing heavy multitasking and presentations.',
                price=95999.00,
                category='Laptop',
                image='https://m.media-amazon.com/images/I/81pPKd-2+ZL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
            
            # Smartwatches - Fitness vs Feature-rich
            Product(
                name='Fitness Tracker Watch',
                description='Basic fitness tracker with heart rate monitor, step counter, 7-day battery, water resistant. Great for fitness enthusiasts on a budget.',
                price=3999.00,
                category='Wearable',
                image='https://m.media-amazon.com/images/I/61GUahwR2EL._SL1100_.jpg',
                created_at=datetime.utcnow()
            ),
            Product(
                name='Premium Smart Watch Pro',
                description='Advanced smartwatch with GPS, health monitoring, ECG, blood oxygen, app support, 2-day battery. Perfect for tech-savvy health-conscious users.',
                price=34999.00,
                category='Wearable',
                image='https://m.media-amazon.com/images/I/61GUahwR2EL._SL1100_.jpg',
                created_at=datetime.utcnow()
            ),
            
            # Tablets - Basic vs Pro
            Product(
                name='Basic Tablet 10"',
                description='Entry-level tablet with 10.1" display, 3GB RAM, 32GB storage, 8-hour battery. Good for reading, browsing, and light entertainment.',
                price=14999.00,
                category='Mobile',
                image='https://m.media-amazon.com/images/I/71qWb6v6GAL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
            Product(
                name='Professional Tablet Pro 12"',
                description='Premium tablet with 12.4" 2K display, 8GB RAM, 256GB storage, stylus support, keyboard compatible. Perfect for creative professionals and artists.',
                price=48999.00,
                category='Mobile',
                image='https://m.media-amazon.com/images/I/71qWb6v6GAL._SL1500_.jpg',
                created_at=datetime.utcnow()
            ),
        ]
        
        # Add products to database
        for product in new_products:
            db.session.add(product)
            print(f"\n+ Added: {product.name}")
            print(f"  Price: Rs.{product.price:,.2f}")
            print(f"  Category: {product.category}")
        
        db.session.commit()
        
        print("\n" + "=" * 70)
        print(f"Successfully added {len(new_products)} products!")
        print("=" * 70)
        
        # Show total count
        total = Product.query.count()
        print(f"\nTotal products in database: {total}")

if __name__ == '__main__':
    try:
        add_comparison_products()
        print("\nProducts added successfully!")
        print("The chatbot can now make product comparisons.")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
