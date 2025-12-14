# Spark Telcore - ER Diagram Documentation

## 📊 Generated ER Diagram

Your personalized Entity-Relationship diagram has been created successfully!

### Files Generated

1. **`spark_telcore_er_diagram.html`** ✅ 
   - **Interactive HTML version** (READY TO USE)
   - Open in any web browser
   - Beautiful, responsive design with Spark Telcore branding
   - Hover effects and animations
   - No additional dependencies needed

2. **`generate_er_diagram_html.py`**
   - Python script to regenerate the HTML diagram anytime
   - Run: `python generate_er_diagram_html.py`

3. **`generate_er_diagram.py`**
   - Alternative script for PNG/PDF generation (requires Graphviz)
   - See instructions below if you want image formats

---

## 🗄️ Database Schema Overview

### Tables

#### 👤 **USERS**
- Stores user account information
- Includes admin privileges flag (`is_admin`)
- Primary Key: `id`

#### 📦 **PRODUCTS**
- Stores all product information
- Includes name, price, description, category, image
- Primary Key: `id`

#### 🛒 **CART_ITEMS**
- Manages shopping cart for both logged-in users and guests
- Links users/sessions to products
- Foreign Keys: `user_id` → users, `product_id` → products

#### 📋 **ORDERS**
- Stores completed purchase orders
- Tracks username, product, quantity, total price
- Primary Key: `id`

#### 📝 **ORDER_ITEMS**
- Detailed line items for each order
- Links orders to products with quantity and price at time of purchase
- Foreign Keys: `order_id` → orders, `product_id` → products

#### 💬 **CHAT_LOGS**
- Stores chatbot conversation history
- Links to users for tracking chat sessions
- Foreign Key: `user_id` → users

---

## 🔗 Relationships

| From Table | Relationship | To Table | Description |
|------------|--------------|----------|-------------|
| USERS | 1:N | CART_ITEMS | One user can have many cart items |
| USERS | 1:N | CHAT_LOGS | One user can have many chat messages |
| PRODUCTS | 1:N | CART_ITEMS | One product can be in many carts |
| PRODUCTS | 1:N | ORDER_ITEMS | One product can be in many orders |
| ORDERS | 1:N | ORDER_ITEMS | One order can have many items |

---

## 🎨 Design Features

- **Color-coded tables** by functional category
  - Blue: User-related
  - Orange: Product-related  
  - Green: Order-related
  - Purple: Chat-related

- **Interactive elements**
  - Hover animations on tables
  - Responsive grid layout
  - Mobile-friendly design

- **Clear visual hierarchy**
  - Primary keys marked with 🔑
  - Foreign keys marked with 🔗
  - Constraints and types clearly labeled

---

## 📥 Optional: Generate PNG/PDF Versions

If you want static image formats (PNG/PDF), you need to install Graphviz:

### Windows Installation

1. **Download Graphviz:**
   - Visit: https://graphviz.org/download/
   - Download the Windows installer (e.g., `graphviz-x.x.x-win64.msi`)

2. **Install Graphviz:**
   - Run the installer
   - **Important:** During installation, check "Add to PATH" option
   - Or manually add `C:\Program Files\Graphviz\bin` to your system PATH

3. **Verify Installation:**
   ```powershell
   dot -V
   ```
   Should display version information

4. **Generate PNG/PDF:**
   ```powershell
   python generate_er_diagram.py
   ```
   This will create:
   - `spark_telcore_er_diagram.png`
   - `spark_telcore_er_diagram_pdf.pdf`

---

## 🔄 Regenerating the Diagram

Anytime you update your database schema in `models.py`, you can regenerate the diagram:

```powershell
# For HTML version (always works)
python generate_er_diagram_html.py

# For PNG/PDF version (requires Graphviz)
python generate_er_diagram.py
```

---

## 💡 Tips

1. **For presentations:** Use the HTML version - it's interactive and impressive
2. **For documentation:** Generate PDF version for formal documentation
3. **For quick reference:** Keep the HTML file open in a browser tab while coding
4. **Customize colors:** Edit `generate_er_diagram_html.py` to change the color scheme

---

## 📝 Database Notes

- **Guest Shopping:** The `cart_items.session_id` allows anonymous users to shop without creating an account
- **Admin System:** The `users.is_admin` flag controls access to the admin dashboard
- **Order History:** Orders are tracked by username (can be "Guest" for anonymous checkouts)
- **Price Tracking:** `order_items.price` preserves the price at time of purchase
- **Chat Logs:** Currently requires `user_id` (logged-in users only)

---

**Generated:** October 2025  
**Application:** Spark Telcore E-commerce Platform  
**Framework:** Flask + SQLAlchemy + MySQL
