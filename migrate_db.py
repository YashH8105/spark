"""
Safe Database Migration Script
This script will add new tables WITHOUT dropping existing ones
Use this when you have existing data you want to preserve
"""

from app import app, db
from models import Product, User, CartItem, Order, OrderItem, ChatMessage
from sqlalchemy import inspect, text

def check_table_exists(table_name):
    """Check if a table exists in the database"""
    inspector = inspect(db.engine)
    return table_name in inspector.get_table_names()

def migrate_database():
    """Safely migrate database - only create new tables"""
    
    with app.app_context():
        print("=" * 60)
        print("Database Migration - Safe Mode")
        print("=" * 60)
        
        # Get current tables
        inspector = inspect(db.engine)
        existing_tables = inspector.get_table_names()
        
        print(f"\nExisting tables in 'spark' database:")
        for table in existing_tables:
            print(f"  ✓ {table}")
        
        print(f"\nRequired tables for e-commerce app:")
        required_tables = ['products', 'users', 'cart_items', 'orders', 'order_items', 'chat_logs']
        for table in required_tables:
            status = "EXISTS" if table in existing_tables else "NEEDS CREATION"
            symbol = "✓" if table in existing_tables else "+"
            print(f"  {symbol} {table} - {status}")
        
        # Create only new tables (won't affect existing tables)
        print(f"\n{'='*60}")
        print("Creating new tables (existing tables will NOT be modified)...")
        print(f"{'='*60}\n")
        
        try:
            db.create_all()
            print("✓ Database tables created successfully!")
        except Exception as e:
            print(f"✗ Error creating tables: {e}")
            return False
        
        # Check if products table needs sample data
        if not check_table_exists('products') or Product.query.count() == 0:
            print("\nAdding sample products...")
            add_sample_products()
        else:
            print(f"\nProducts table already has data ({Product.query.count()} products)")
            print("Sample products will NOT be added to preserve existing data.")
        
        print(f"\n{'='*60}")
        print("Migration Complete!")
        print(f"{'='*60}")
        
        # Display final state
        print("\nFinal database state:")
        inspector = inspect(db.engine)
        all_tables = inspector.get_table_names()
        for table in all_tables:
            print(f"  ✓ {table}")
        
        print(f"\nYou can now run: python app.py")
        return True

def add_sample_products():
    """Add sample products if needed"""
    products = [
        Product(
            name='Wireless Headphones',
            price=79.99,
            category='Electronics',
            image='https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400',
            description='High-quality wireless headphones with noise cancellation',
            stock=50
        ),
        Product(
            name='Smart Watch',
            price=199.99,
            category='Electronics',
            image='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400',
            description='Feature-rich smartwatch with fitness tracking',
            stock=30
        ),
        Product(
            name='Laptop Backpack',
            price=49.99,
            category='Accessories',
            image='https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400',
            description='Durable laptop backpack with multiple compartments',
            stock=100
        ),
        Product(
            name='USB-C Cable',
            price=19.99,
            category='Accessories',
            image='https://images.unsplash.com/photo-1583863788434-e58a36330cf0?w=400',
            description='Fast charging USB-C cable, 6ft length',
            stock=200
        ),
        Product(
            name='Bluetooth Speaker',
            price=59.99,
            category='Electronics',
            image='https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400',
            description='Portable Bluetooth speaker with 12-hour battery life',
            stock=75
        ),
        Product(
            name='Phone Case',
            price=24.99,
            category='Accessories',
            image='https://images.unsplash.com/photo-1601593346740-925612772716?w=400',
            description='Shockproof phone case with elegant design',
            stock=150
        )
    ]
    
    for product in products:
        db.session.add(product)
    
    db.session.commit()
    print(f"✓ Added {len(products)} sample products")

def view_existing_data():
    """View what data exists in the database"""
    with app.app_context():
        print("\n" + "=" * 60)
        print("Current Database Content")
        print("=" * 60)
        
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        for table in tables:
            try:
                result = db.session.execute(text(f"SELECT COUNT(*) FROM {table}"))
                count = result.scalar()
                print(f"\n{table}: {count} records")
                
                # Show sample data for small tables
                if count > 0 and count <= 10:
                    result = db.session.execute(text(f"SELECT * FROM {table} LIMIT 5"))
                    print("  Sample records:")
                    for row in result:
                        print(f"    {dict(row._mapping)}")
            except Exception as e:
                print(f"\n{table}: Unable to read ({str(e)})")

if __name__ == '__main__':
    import sys
    
    print("=" * 60)
    print("Safe Database Migration Tool")
    print("=" * 60)
    print("\nThis script will:")
    print("  ✓ Create new tables needed for the e-commerce app")
    print("  ✓ Preserve all your existing data")
    print("  ✗ NOT drop or modify existing tables")
    
    if len(sys.argv) > 1 and sys.argv[1] == '--view':
        view_existing_data()
    else:
        response = input("\nProceed with migration? (yes/no): ").strip().lower()
        
        if response in ['yes', 'y']:
            try:
                migrate_database()
                print("\n✓ Migration successful!")
            except Exception as e:
                print(f"\n✗ Migration failed: {e}")
                print("\nPlease check:")
                print("  1. MySQL server is running on port 3308")
                print("  2. Database 'spark' exists and is accessible")
                print("  3. Credentials in config.py are correct")
        else:
            print("\nMigration cancelled.")
    
    print("\nTo view existing data, run: python migrate_db.py --view")
