"""
Add stock column to products table
"""

from app import app, db
from sqlalchemy import text

def add_stock_column():
    """Add stock column to products table"""
    
    with app.app_context():
        print("=" * 70)
        print("Adding Stock Column to Products Table")
        print("=" * 70)
        
        try:
            # Check if column already exists
            result = db.session.execute(text("SHOW COLUMNS FROM products LIKE 'stock'"))
            if result.fetchone():
                print("\n✓ Stock column already exists!")
            else:
                # Add the stock column with default value 100
                db.session.execute(text(
                    "ALTER TABLE products ADD COLUMN stock INT DEFAULT 100 AFTER category"
                ))
                db.session.commit()
                print("\n✓ Stock column added successfully!")
            
            # Verify the column was added
            result = db.session.execute(text("DESCRIBE products"))
            print("\nCurrent products table structure:")
            for row in result:
                print(f"  - {row[0]}: {row[1]}")
            
            print("\n" + "=" * 70)
            print("Migration Complete!")
            print("=" * 70)
            
        except Exception as e:
            db.session.rollback()
            print(f"\n✗ Error: {e}")
            print("\nIf the error persists, try running this SQL directly:")
            print("ALTER TABLE products ADD COLUMN stock INT DEFAULT 100 AFTER category;")

if __name__ == '__main__':
    add_stock_column()
