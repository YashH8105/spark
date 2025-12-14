"""
Add is_admin column to users table
"""

from app import app, db
from sqlalchemy import text

def add_admin_column():
    """Add is_admin column to existing users table"""
    
    with app.app_context():
        print("=" * 70)
        print("Adding is_admin Column to Users Table")
        print("=" * 70)
        
        try:
            # Add is_admin column
            with db.engine.connect() as conn:
                # Check if column already exists
                result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'is_admin'"))
                if result.fetchone():
                    print("\nis_admin column already exists!")
                else:
                    # Add the column
                    conn.execute(text("ALTER TABLE users ADD COLUMN is_admin TINYINT(1) NOT NULL DEFAULT 0"))
                    conn.commit()
                    print("\nis_admin column added successfully!")
            
            print("\n" + "=" * 70)
            print("Database migration completed!")
            print("=" * 70)
            
        except Exception as e:
            print(f"\nError: {e}")
            raise

if __name__ == '__main__':
    try:
        add_admin_column()
        print("\nNow run: python create_admin.py")
    except Exception as e:
        print(f"\nMigration failed: {e}")
        import traceback
        traceback.print_exc()
