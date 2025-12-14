"""
Create admin user
"""

from app import app, db
from models import User
from werkzeug.security import generate_password_hash

def create_admin():
    """Create an admin user"""
    
    with app.app_context():
        print("=" * 70)
        print("Creating Admin User")
        print("=" * 70)
        
        # Check if admin already exists
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            # Update existing user to admin
            admin.is_admin = True
            db.session.commit()
            print("\nExisting 'admin' user updated to admin privileges.")
        else:
            # Create new admin user
            admin_password = generate_password_hash('admin123')
            new_admin = User(
                username='admin',
                password=admin_password,
                is_admin=True
            )
            db.session.add(new_admin)
            db.session.commit()
            print("\nNew admin user created!")
        
        print("\nAdmin Credentials:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\n" + "=" * 70)
        print("Admin user is ready!")
        print("Login at: http://localhost:5000/admin/login")
        print("=" * 70)

if __name__ == '__main__':
    try:
        create_admin()
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
