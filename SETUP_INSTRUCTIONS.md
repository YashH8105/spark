# MySQL Database Setup Instructions

Follow these steps to set up the MySQL database for your e-commerce application.

## Prerequisites

1. **MySQL Server**: Ensure MySQL is installed and running on your system
   - Download from: https://dev.mysql.com/downloads/mysql/
   - Or install via package manager

2. **Python Dependencies**: Install required packages
   ```bash
   pip install -r requirements.txt
   ```

## Step 1: Start MySQL Server

### Windows:
```bash
# MySQL should start automatically with XAMPP/WAMP
# Or start MySQL service from Services
net start MySQL80
```

### macOS:
```bash
mysql.server start
```

### Linux:
```bash
sudo systemctl start mysql
```

## Step 2: Create Database

Open MySQL command line or use a GUI tool (phpMyAdmin, MySQL Workbench, etc.)

```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE ecommerce_db;

-- Verify database was created
SHOW DATABASES;

-- Exit MySQL
EXIT;
```

## Step 3: Configure Database Connection

Edit `config.py` and update the database URI with your credentials:

```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://username:password@localhost:3306/ecommerce_db'
```

Replace:
- `username`: Your MySQL username (default: `root`)
- `password`: Your MySQL password (leave empty if no password)
- `localhost`: Your MySQL host (usually localhost)
- `3306`: MySQL port (default: 3306)
- `ecommerce_db`: Database name

### Example configurations:

**No password (default XAMPP/WAMP):**
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost:3306/ecommerce_db'
```

**With password:**
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:mypassword@localhost:3306/ecommerce_db'
```

## Step 4: Initialize Database Tables

Run the initialization script to create tables and populate sample data:

```bash
python init_db.py
```

This will:
- Create all necessary database tables
- Add 8 sample products
- Display confirmation of created records

Expected output:
```
==================================================
E-Commerce Database Initialization
==================================================
Dropping existing tables...
Creating tables...
Adding sample products...
Added 8 products to database!

Database initialization complete!
Total products: 8

=== Products in Database ===
ID: 1 | Wireless Headphones | $79.99 | Stock: 50
ID: 2 | Smart Watch | $199.99 | Stock: 30
...
```

## Step 5: Run the Application

Start the Flask application:

```bash
python app.py
```

Visit: http://localhost:5000

## Database Tables

The application creates the following tables:

1. **products** - Product catalog
2. **users** - User accounts (for future authentication)
3. **cart_items** - Shopping cart items
4. **orders** - Customer orders
5. **order_items** - Items in each order
6. **chat_messages** - Chatbot conversation history

## Troubleshooting

### Error: "Can't connect to MySQL server"
- Ensure MySQL server is running
- Check if port 3306 is available
- Verify firewall settings

### Error: "Access denied for user"
- Check username and password in `config.py`
- Ensure user has proper permissions

### Error: "Unknown database 'ecommerce_db'"
- Create the database using Step 2
- Verify database name in `config.py`

### Error: "No module named 'pymysql'"
- Install dependencies: `pip install -r requirements.txt`

## Verifying Database

To verify the database was set up correctly:

```sql
-- Login to MySQL
mysql -u root -p

-- Use the database
USE ecommerce_db;

-- Show all tables
SHOW TABLES;

-- View products
SELECT * FROM products;

-- View table structure
DESCRIBE products;
```

## Managing Database

### Backup Database:
```bash
mysqldump -u root -p ecommerce_db > backup.sql
```

### Restore Database:
```bash
mysql -u root -p ecommerce_db < backup.sql
```

### Reset Database:
Simply run the initialization script again:
```bash
python init_db.py
```

## Using Environment Variables (Recommended for Production)

Instead of hardcoding credentials in `config.py`, use environment variables:

```bash
# Windows
set DATABASE_URL=mysql+pymysql://root:password@localhost:3306/ecommerce_db

# macOS/Linux
export DATABASE_URL=mysql+pymysql://root:password@localhost:3306/ecommerce_db
```

Then in `config.py`, it will automatically use the environment variable.

## Next Steps

After successful setup:

1. ✅ Browse products at http://localhost:5000
2. ✅ Add products to cart
3. ✅ Test the chatbot
4. ✅ All data is now persisted in MySQL database

For production deployment:
- Change the secret key in `config.py`
- Use production configuration
- Set up proper database backups
- Configure SSL/TLS
- Use environment variables for sensitive data
