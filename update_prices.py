"""
Update product prices to realistic Indian Rupee values
"""

from app import app, db
from models import Product

# Define realistic prices for different product categories in INR
product_prices = {
    'Wireless Headphones': 3499.00,
    'Smartphone Pro': 15999.00,
    'Bluetooth Speaker': 2299.00,
    'Gaming Laptop X': 89999.00,
    'Smartwatch Series 5': 24999.00,
    'Laptop Pro X': 75999.00,
    'Smartphone Ultra': 45999.00,
    'Tablet Plus': 32999.00,
    'DSLR Camera': 54999.00,
    'Mechanical Keyboard': 4999.00,
    'Gaming Mouse': 2499.00,
}

def update_product_prices():
    """Update prices for all products"""
    
    with app.app_context():
        print("=" * 70)
        print("Updating Product Prices")
        print("=" * 70)
        
        products = Product.query.all()
        updated_count = 0
        
        for product in products:
            old_price = float(product.price)
            
            # Try to match by exact name first
            if product.name in product_prices:
                new_price = product_prices[product.name]
            # Otherwise assign prices based on category and product type
            elif 'laptop' in product.name.lower() or 'gaming laptop' in product.name.lower():
                new_price = 75999.00
            elif 'smartphone' in product.name.lower() or 'phone' in product.name.lower():
                new_price = 35999.00
            elif 'tablet' in product.name.lower():
                new_price = 28999.00
            elif 'smartwatch' in product.name.lower() or 'watch' in product.name.lower():
                new_price = 19999.00
            elif 'headphone' in product.name.lower() or 'earphone' in product.name.lower():
                new_price = 3499.00
            elif 'speaker' in product.name.lower():
                new_price = 2299.00
            elif 'camera' in product.name.lower():
                new_price = 54999.00
            elif 'keyboard' in product.name.lower():
                new_price = 4999.00
            elif 'mouse' in product.name.lower():
                new_price = 2499.00
            elif 'cable' in product.name.lower() or 'charger' in product.name.lower():
                new_price = 799.00
            elif 'case' in product.name.lower() or 'cover' in product.name.lower():
                new_price = 599.00
            elif 'backpack' in product.name.lower() or 'bag' in product.name.lower():
                new_price = 1999.00
            elif 'powerbank' in product.name.lower() or 'power bank' in product.name.lower():
                new_price = 1499.00
            else:
                # Default price based on category
                if product.category and 'electronics' in product.category.lower():
                    new_price = 9999.00
                else:
                    new_price = 1999.00
            
            # Update the price
            product.price = new_price
            updated_count += 1
            
            print(f"\n{product.id}. {product.name}")
            print(f"   Category: {product.category}")
            print(f"   Old Price: Rs.{old_price:,.2f}")
            print(f"   New Price: Rs.{new_price:,.2f}")
        
        # Commit all changes
        db.session.commit()
        
        print("\n" + "=" * 70)
        print(f"Successfully updated {updated_count} products!")
        print("=" * 70)
        
        # Show summary
        print("\nPrice Summary:")
        print(f"  Lowest Price:  Rs.{min(float(p.price) for p in products):,.2f}")
        print(f"  Highest Price: Rs.{max(float(p.price) for p in products):,.2f}")
        print(f"  Average Price: Rs.{sum(float(p.price) for p in products) / len(products):,.2f}")

if __name__ == '__main__':
    try:
        update_product_prices()
        print("\nPrices updated successfully!")
        print("Refresh your website to see the new prices.")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
