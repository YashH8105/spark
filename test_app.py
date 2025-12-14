"""
Test if the app can start without errors
"""

print("Testing Flask app imports and configuration...")
print("="*60)

try:
    print("\n1. Testing imports...")
    from app import app, db
    from models import Product, User, CartItem, Order, OrderItem, ChatMessage
    print("   OK - All imports successful")
    
    print("\n2. Testing app context...")
    with app.app_context():
        print("   OK - App context created")
        
        print("\n3. Testing database connection...")
        products = Product.query.limit(3).all()
        print(f"   OK - Found {len(products)} products in database")
        
        for product in products:
            print(f"      - {product.name}: ${float(product.price):.2f}")
        
        print("\n4. Testing models...")
        print(f"   - Total products: {Product.query.count()}")
        print(f"   - Total users: {User.query.count()}")
        print(f"   - Total orders: {Order.query.count()}")
        print(f"   - Total cart items: {CartItem.query.count()}")
        
    print("\n" + "="*60)
    print("SUCCESS! Your application is configured correctly.")
    print("="*60)
    print("\nYou can now run: python app.py")
    print("Then visit: http://localhost:5000")
    
except Exception as e:
    print(f"\nERROR: {e}")
    print("\nPlease check the error message above.")
    import traceback
    traceback.print_exc()
