# Spark Telcore - Database Documentation

## Database Overview
- **Database Name**: `spark`
- **Database Type**: MySQL (MariaDB)
- **Port**: 3308
- **Character Set**: UTF8MB4
- **Engine**: InnoDB

## Database Schema Summary

The database consists of 5 main tables:
1. **users** - User account management
2. **products** - Product catalog
3. **cart_items** - Shopping cart management
4. **orders** - Order records
5. **order_items** - Order line items
6. **chat_logs** - Chatbot conversation logs

---

## Table Definitions

### 1. users
**Purpose**: Stores user account information including authentication credentials and admin status

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique user identifier |
| username | VARCHAR(100) | NOT NULL | User's username for login |
| password | VARCHAR(255) | NOT NULL | Hashed password (using scrypt algorithm) |
| is_admin | TINYINT(1) | NOT NULL, DEFAULT 0 | Admin flag (0=regular user, 1=admin) |

**Indexes**:
- PRIMARY KEY on `id`

**Relationships**:
- One user has many cart_items (One-to-Many)
- One user has many chat_logs (One-to-Many)

**Sample Data**:
- Default admin: username='admin', is_admin=1
- Regular users: 'harjani', 'sid', etc.

---

### 2. products
**Purpose**: Stores the product catalog with details and pricing

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique product identifier |
| name | VARCHAR(100) | NOT NULL | Product name |
| description | TEXT | NULL | Detailed product description |
| price | FLOAT | NOT NULL | Product price in INR |
| image | VARCHAR(255) | NULL | URL to product image |
| category | VARCHAR(50) | NULL | Product category (Electronics/Accessories) |
| created_at | DATETIME | NOT NULL | Timestamp when product was added |

**Indexes**:
- PRIMARY KEY on `id`

**Relationships**:
- One product has many cart_items (One-to-Many)
- One product has many order_items (One-to-Many)

**Categories**:
- Electronics: Headphones, Smart Watches, Speakers, etc.
- Accessories: Cases, Cables, Backpacks, etc.

**Sample Products**:
- 20 products ranging from ₹499 to ₹15,999
- Mix of electronics and accessories

---

### 3. cart_items
**Purpose**: Manages shopping cart items for both logged-in and guest users

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique cart item identifier |
| user_id | INT(11) | NULL, FOREIGN KEY → users.id | Reference to logged-in user (NULL for guests) |
| session_id | VARCHAR(255) | NULL | Session identifier for guest users |
| product_id | INT(11) | NOT NULL, FOREIGN KEY → products.id | Reference to product |
| quantity | INT(11) | NOT NULL, DEFAULT 1 | Number of items in cart |
| created_at | DATETIME | NULL | Timestamp when item was added to cart |

**Indexes**:
- PRIMARY KEY on `id`
- INDEX on `user_id`
- INDEX on `product_id`

**Foreign Keys**:
- `user_id` REFERENCES `users(id)` ON DELETE CASCADE
- `product_id` REFERENCES `products(id)` ON DELETE CASCADE

**Business Logic**:
- Guest users: `user_id` is NULL, identified by `session_id`
- Logged-in users: `user_id` is set, `session_id` may be NULL
- Items are automatically deleted when user or product is deleted (CASCADE)

---

### 4. orders
**Purpose**: Stores order header information

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique order identifier |
| username | VARCHAR(50) | NOT NULL | Username or "Guest" for anonymous orders |
| product_name | VARCHAR(100) | NOT NULL | Product name (denormalized for history) |
| quantity | INT(11) | NOT NULL | Quantity ordered |
| total_price | FLOAT | NOT NULL | Total order amount in INR |
| purchase_date | DATETIME | NOT NULL | Order timestamp |

**Indexes**:
- PRIMARY KEY on `id`

**Relationships**:
- One order has many order_items (One-to-Many)

**Notes**:
- This table stores denormalized data (username, product_name) for historical record keeping
- Guest orders are marked with username='Guest'
- Does NOT have a foreign key to users table (allows guest orders)

---

### 5. order_items
**Purpose**: Stores individual line items for each order

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique order item identifier |
| order_id | INT(11) | NOT NULL, FOREIGN KEY → orders.id | Reference to parent order |
| product_id | INT(11) | NOT NULL, FOREIGN KEY → products.id | Reference to product |
| quantity | INT(11) | NOT NULL | Quantity of this product in the order |
| price | FLOAT | NOT NULL | Price at time of purchase (historical) |

**Indexes**:
- PRIMARY KEY on `id`
- INDEX on `order_id`
- INDEX on `product_id`

**Foreign Keys**:
- `order_id` REFERENCES `orders(id)` ON DELETE CASCADE
- `product_id` REFERENCES `products(id)` ON DELETE RESTRICT

**Business Logic**:
- Stores the price at the time of order (historical pricing)
- Multiple line items can reference the same product
- Order items are deleted when parent order is deleted (CASCADE)

---

### 6. chat_logs
**Purpose**: Stores chatbot conversation history

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| id | INT(11) | PRIMARY KEY, AUTO_INCREMENT | Unique chat log identifier |
| user_id | INT(11) | NOT NULL, FOREIGN KEY → users.id | Reference to user |
| query | TEXT | NOT NULL | User's message/query |
| bot_response | TEXT | NULL | Chatbot's response |
| created_at | DATETIME | NOT NULL | Timestamp of conversation |

**Indexes**:
- PRIMARY KEY on `id`
- INDEX on `user_id`

**Foreign Keys**:
- `user_id` REFERENCES `users(id)` ON DELETE CASCADE

**Notes**:
- Only available for logged-in users
- Guest users' chat sessions are not logged to database
- Conversations are deleted when user is deleted (CASCADE)

---

## Entity Relationship Diagram

```
┌──────────────┐
│    users     │
│──────────────│
│ *id          │───┐
│  username    │   │
│  password    │   │
│  is_admin    │   │
└──────────────┘   │
                   │
                   │ 1:N
                   │
         ┌─────────┴──────────┬─────────────────┐
         │                    │                 │
         ▼                    ▼                 ▼
┌──────────────┐    ┌──────────────┐   ┌──────────────┐
│  cart_items  │    │  chat_logs   │   │              │
│──────────────│    │──────────────│   │              │
│ *id          │    │ *id          │   │              │
│  user_id     │───┐│  user_id     │   │              │
│  session_id  │   ││  query       │   │              │
│  product_id  │   ││  bot_response│   │              │
│  quantity    │   ││  created_at  │   │              │
│  created_at  │   │└──────────────┘   │              │
└──────────────┘   │                   │              │
         │         │                   │              │
         │         │                   │              │
         ▼         │                   │              │
┌──────────────┐   │           ┌──────────────┐       │
│   products   │◄──┘           │    orders    │       │
│──────────────│               │──────────────│       │
│ *id          │◄──┐           │ *id          │◄──┐   │
│  name        │   │           │  username    │   │   │
│  description │   │           │  product_name│   │   │
│  price       │   │           │  quantity    │   │   │
│  image       │   │           │  total_price │   │   │
│  category    │   │           │  purchase_date│  │   │
│  created_at  │   │           └──────────────┘   │   │
└──────────────┘   │                   │           │   │
                   │                   │ 1:N       │   │
                   │                   │           │   │
                   │                   ▼           │   │
                   │           ┌──────────────┐   │   │
                   └───────────┤ order_items  │   │   │
                               │──────────────│   │   │
                               │ *id          │   │   │
                               │  order_id    │───┘   │
                               │  product_id  │───────┘
                               │  quantity    │
                               │  price       │
                               └──────────────┘

Legend:
  *  = Primary Key
  ── = Foreign Key Relationship
  1:N = One-to-Many Relationship
```

---

## Database Constraints

### Primary Keys
All tables have an auto-incrementing integer primary key named `id`

### Foreign Key Constraints

| Table | Column | References | On Delete Action |
|-------|--------|------------|------------------|
| cart_items | user_id | users(id) | CASCADE |
| cart_items | product_id | products(id) | CASCADE |
| chat_logs | user_id | users(id) | CASCADE |
| order_items | order_id | orders(id) | CASCADE |
| order_items | product_id | products(id) | RESTRICT |

### NOT NULL Constraints
- **users**: username, password, is_admin
- **products**: name, price, created_at
- **cart_items**: product_id, quantity
- **orders**: username, product_name, quantity, total_price, purchase_date
- **order_items**: order_id, product_id, quantity, price
- **chat_logs**: user_id, query, created_at

---

## Data Types and Storage

### String Fields
- **VARCHAR(50)**: Short text fields (e.g., category)
- **VARCHAR(100)**: Medium text fields (e.g., username, product names)
- **VARCHAR(255)**: Long text fields (e.g., passwords, URLs, session IDs)
- **TEXT**: Unlimited text (e.g., descriptions, chat messages)

### Numeric Fields
- **INT(11)**: All integer fields (IDs, quantities)
- **FLOAT**: Decimal numbers (prices)
- **TINYINT(1)**: Boolean flags (is_admin)

### Date/Time Fields
- **DATETIME**: All timestamp fields (created_at, purchase_date)

---

## Indexing Strategy

### Current Indexes
1. **Primary Keys**: All tables have indexed primary keys
2. **Foreign Keys**: All foreign key columns are indexed
   - cart_items: user_id, product_id
   - chat_logs: user_id
   - order_items: order_id, product_id

### Recommended Additional Indexes
For better query performance, consider adding:

```sql
-- Index on product category for filtering
CREATE INDEX idx_product_category ON products(category);

-- Index on order purchase date for date range queries
CREATE INDEX idx_order_purchase_date ON orders(purchase_date);

-- Index on cart_items session_id for guest cart lookups
CREATE INDEX idx_cart_session_id ON cart_items(session_id);

-- Composite index for user orders
CREATE INDEX idx_orders_username_date ON orders(username, purchase_date);
```

---

## Data Integrity Rules

### Business Rules Enforced by Database

1. **User Authentication**
   - Passwords must be hashed (scrypt:32768:8:1 format)
   - Usernames must be unique (should add UNIQUE constraint)

2. **Products**
   - Prices must be positive (should add CHECK constraint)
   - Categories limited to specific values

3. **Cart Management**
   - Each cart item must reference a valid product
   - Quantity must be at least 1
   - Either user_id OR session_id must be present

4. **Orders**
   - Purchase date defaults to current timestamp
   - Order items cascade delete with order
   - Historical pricing preserved in order_items

5. **Chat Logs**
   - Only logged-in users can have chat history
   - Queries and responses stored for analytics

---

## Data Migration Notes

### From Legacy System
- The database was migrated from phpMyAdmin export
- Original data includes 20 sample products
- 3 sample users (including admin)
- 6 sample orders

### Future Improvements

1. **Add Constraints**
```sql
-- Unique username
ALTER TABLE users ADD UNIQUE KEY unique_username (username);

-- Positive prices
ALTER TABLE products ADD CHECK (price > 0);

-- Valid quantities
ALTER TABLE cart_items ADD CHECK (quantity > 0);
ALTER TABLE order_items ADD CHECK (quantity > 0);

-- Either user_id or session_id must exist
ALTER TABLE cart_items ADD CHECK (user_id IS NOT NULL OR session_id IS NOT NULL);
```

2. **Add Timestamps**
```sql
-- Add updated_at columns
ALTER TABLE users ADD COLUMN updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP;
ALTER TABLE products ADD COLUMN updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP;
```

3. **Normalize Orders Table**
```sql
-- Add user_id foreign key to orders
ALTER TABLE orders ADD COLUMN user_id INT(11) NULL;
ALTER TABLE orders ADD CONSTRAINT fk_orders_user FOREIGN KEY (user_id) REFERENCES users(id);
```

---

## Backup and Maintenance

### Backup Strategy
```bash
# Full database backup
mysqldump -u root -p --databases spark > spark_backup_$(date +%Y%m%d).sql

# Structure only backup
mysqldump -u root -p --no-data spark > spark_structure.sql

# Data only backup
mysqldump -u root -p --no-create-info spark > spark_data.sql
```

### Regular Maintenance
```sql
-- Optimize tables
OPTIMIZE TABLE users, products, cart_items, orders, order_items, chat_logs;

-- Analyze tables for query optimization
ANALYZE TABLE users, products, cart_items, orders, order_items, chat_logs;

-- Check table integrity
CHECK TABLE users, products, cart_items, orders, order_items, chat_logs;

-- Clean old guest cart items (older than 7 days)
DELETE FROM cart_items 
WHERE session_id IS NOT NULL 
AND user_id IS NULL 
AND created_at < DATE_SUB(NOW(), INTERVAL 7 DAY);
```

---

## Security Considerations

### Current Security Measures
1. **Password Hashing**: Using Werkzeug's scrypt algorithm
2. **SQL Injection Prevention**: Using SQLAlchemy ORM with parameterized queries
3. **Session Management**: Secure session IDs generated with os.urandom(24)

### Recommended Enhancements
1. Add database user with limited privileges (not root)
2. Enable SSL/TLS for database connections
3. Implement database connection pooling
4. Regular security audits
5. Encrypt sensitive data at rest

---

## Performance Metrics

### Table Size Estimates (with current data)

| Table | Rows | Approx Size |
|-------|------|-------------|
| users | 3 | ~1 KB |
| products | 20 | ~10 KB |
| cart_items | Variable | ~1 KB |
| orders | 6 | ~2 KB |
| order_items | 0 | ~0 KB |
| chat_logs | 0 | ~0 KB |

### Query Performance Tips
1. Use indexes on frequently queried columns
2. Avoid SELECT * - specify needed columns
3. Use LIMIT for large result sets
4. Implement caching for product catalog
5. Use prepared statements for repeated queries

---

## Connection Information

### Development Environment
```python
DATABASE_URL = 'mysql+pymysql://root:@localhost:3308/spark'
```

### Connection Parameters
- **Host**: localhost
- **Port**: 3308
- **Database**: spark
- **User**: root
- **Charset**: utf8mb4
- **Engine**: InnoDB

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-10-04 | Initial database creation |
| 1.1 | 2025-10-05 | Added sample products and orders |
| 1.2 | 2025-10-15 | Database dump and documentation |

---

## Contact and Support

For database-related queries or issues:
- **Email**: support@sparktelcore.com
- **Documentation**: README.md
- **ER Diagram**: ER_DIAGRAM_README.md

---

*Last Updated: November 1, 2025*
