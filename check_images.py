"""
Check product images in database
"""

from app import app, db
from models import Product

with app.app_context():
    products = Product.query.all()
    
    print("=" * 70)
    print("Product Images Check")
    print("=" * 70)
    
    for product in products:
        image_status = "HAS IMAGE" if product.image and product.image.strip() else "NO IMAGE"
        image_display = product.image[:60] if product.image else "(empty)"
        print(f"\nID {product.id}: {product.name}")
        print(f"  Status: {image_status}")
        print(f"  Image: {image_display}")
