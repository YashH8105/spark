"""
Fix admin password by setting a properly hashed password
"""

from app import app, db
from models import User
from werkzeug.security import generate_password_hash

def fix_admin_password():
    """Update admin password to hashed version"""
    
    with app.app_context():
        print("=" * 70)
        print("Fixing Admin Password")
        print("=" * 70)
        
        # Get admin user
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            # Set new hashed password
            new_password = 'admin123'
            admin.password = generate_password_hash(new_password)
            admin.is_admin = True  # Ensure admin flag is set
            
            db.session.commit()
            
            print("\nAdmin password updated successfully!")
            print("\nAdmin Credentials:")
            print("  Username: admin")
            print("  Password: admin123")
            print("\n" + "=" * 70)
            print("You can now login at: http://localhost:5000/admin/login")
            print("=" * 70)
        else:
            print("\nAdmin user not found. Creating new admin user...")
            
            # Create new admin
            hashed_password = generate_password_hash('admin123')
            new_admin = User(
                username='admin',
                password=hashed_password,
                is_admin=True
            )
            db.session.add(new_admin)
            db.session.commit()
            
            print("\nNew admin user created!")
            print("\nAdmin Credentials:")
            print("  Username: admin")
            print("  Password: admin123")
            print("\n" + "=" * 70)

if __name__ == '__main__':
    try:
        fix_admin_password()
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
