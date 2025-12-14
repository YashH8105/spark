# Spark Telcore - Data Flow Diagrams (DFD)

## Table of Contents
1. [DFD Level 0 - Context Diagram](#dfd-level-0---context-diagram)
2. [DFD Level 1 - Detailed Process Diagram](#dfd-level-1---detailed-process-diagram)
3. [Data Flow Descriptions](#data-flow-descriptions)
4. [Process Descriptions](#process-descriptions)
5. [Data Store Descriptions](#data-store-descriptions)

---

## DFD Level 0 - Context Diagram

### Overview
The Context Diagram shows the entire system as a single process with external entities and the data flows between them.

### Diagram

```mermaid
graph LR
    %% External Entities
    User([User/Customer])
    Admin([Administrator])
    
    %% System
    System[Spark Telcore<br/>E-Commerce System<br/>Process 0]
    
    %% Data Flows from User to System
    User -->|Product Browsing Request| System
    User -->|Add to Cart Request| System
    User -->|Update Cart Request| System
    User -->|Checkout Information| System
    User -->|Chat Queries| System
    User -->|Login Credentials| System
    User -->|Registration Details| System
    
    %% Data Flows from System to User
    System -->|Product Catalog| User
    System -->|Cart Details| User
    System -->|Order Confirmation| User
    System -->|Chat Responses| User
    System -->|Authentication Status| User
    System -->|Session Information| User
    
    %% Data Flows from Admin to System
    Admin -->|Product Details| System
    Admin -->|Admin Login Credentials| System
    Admin -->|Product Updates| System
    Admin -->|Delete Commands| System
    
    %% Data Flows from System to Admin
    System -->|Product List| Admin
    System -->|User List| Admin
    System -->|Order Reports| Admin
    System -->|Admin Dashboard Data| Admin
    
    %% Styling
    classDef entity fill:#FFE5CC,stroke:#FF9933,stroke-width:3px,color:#000
    classDef system fill:#CCE5FF,stroke:#3366FF,stroke-width:4px,color:#000
    
    class User,Admin entity
    class System system
```

### Context Diagram - Text Representation

```
                    Product Browsing Request
                    Add to Cart Request
                    Update Cart Request
                    Checkout Information
    ┌──────────┐    Chat Queries                    ┌────────────────────┐
    │          │    Login Credentials               │                    │
    │   USER   │───────────────────────────────────>│   SPARK TELCORE    │
    │          │                                     │  E-COMMERCE SYSTEM │
    │ Customer │<───────────────────────────────────│    (Process 0)     │
    └──────────┘    Product Catalog                 │                    │
                    Cart Details                    └────────────────────┘
                    Order Confirmation                        │    ▲
                    Chat Responses                            │    │
                    Authentication Status                     │    │
                    Session Information                       │    │
                                                             │    │
                                                             ▼    │
                                                     ┌──────────────┐
                                                     │              │
                                    Product Details  │    ADMIN     │
                                    Product Updates  │              │
                                    Delete Commands  │ Administrator│
                                    Login Credentials│              │
                                                     └──────────────┘
                                                             ▲
                                                             │
                                                   Product List
                                                   User List
                                                   Order Reports
                                                   Dashboard Data
```

### External Entities

| Entity | Description | Interactions |
|--------|-------------|--------------|
| **User/Customer** | End users who browse products, shop, and interact with chatbot | Browse products, manage cart, place orders, chat with bot, login/register |
| **Administrator** | System administrators who manage products and users | Login, add/edit/delete products, view orders, manage users |

---

## DFD Level 1 - Detailed Process Diagram

### Overview
Level 1 DFD breaks down the system into major processes and shows data flows between processes, data stores, and external entities.

### Diagram

```mermaid
graph TB
    %% External Entities
    User([User/Customer])
    Admin([Administrator])
    
    %% Processes
    P1[1.0<br/>User<br/>Authentication]
    P2[2.0<br/>Product<br/>Management]
    P3[3.0<br/>Shopping Cart<br/>Management]
    P4[4.0<br/>Order<br/>Processing]
    P5[5.0<br/>Chatbot<br/>Service]
    P6[6.0<br/>Admin<br/>Management]
    
    %% Data Stores
    DS1((D1: Users))
    DS2((D2: Products))
    DS3((D3: Cart Items))
    DS4((D4: Orders))
    DS5((D5: Order Items))
    DS6((D6: Chat Logs))
    
    %% User to Processes
    User -->|Login/Register Request| P1
    User -->|Browse/Search Request| P2
    User -->|Add/Update/Remove Items| P3
    User -->|Checkout Request| P4
    User -->|Chat Message| P5
    
    %% Admin to Processes
    Admin -->|Admin Login| P1
    Admin -->|Product CRUD Operations| P6
    Admin -->|View Reports| P6
    
    %% Process to User
    P1 -->|Authentication Status| User
    P2 -->|Product Details| User
    P3 -->|Cart Summary| User
    P4 -->|Order Confirmation| User
    P5 -->|Chat Response| User
    
    %% Process to Admin
    P6 -->|Dashboard Data| Admin
    P1 -->|Admin Status| Admin
    
    %% Process 1 (Authentication) to Data Stores
    P1 -->|Verify Credentials| DS1
    P1 -->|Create User| DS1
    DS1 -->|User Data| P1
    
    %% Process 2 (Product Management) to Data Stores
    P2 -->|Query Products| DS2
    DS2 -->|Product Info| P2
    
    %% Process 3 (Cart Management) to Data Stores
    P3 -->|Store Cart Item| DS3
    P3 -->|Update Quantity| DS3
    P3 -->|Remove Item| DS3
    DS3 -->|Cart Data| P3
    DS2 -->|Product Price| P3
    
    %% Process 4 (Order Processing) to Data Stores
    P4 -->|Create Order| DS4
    P4 -->|Create Order Items| DS5
    DS3 -->|Cart Items| P4
    DS2 -->|Product Details| P4
    P4 -->|Clear Cart| DS3
    
    %% Process 5 (Chatbot) to Data Stores
    P5 -->|Log Conversation| DS6
    DS1 -->|User Info| P5
    DS2 -->|Product Info for Queries| P5
    
    %% Process 6 (Admin Management) to Data Stores
    P6 -->|Add/Update/Delete Product| DS2
    P6 -->|Delete User| DS1
    DS2 -->|All Products| P6
    DS1 -->|All Users| P6
    DS4 -->|All Orders| P6
    
    %% Styling
    classDef entity fill:#FFE5CC,stroke:#FF9933,stroke-width:3px,color:#000
    classDef process fill:#CCE5FF,stroke:#3366FF,stroke-width:2px,color:#000
    classDef datastore fill:#E8F5E9,stroke:#2D862D,stroke-width:3px,color:#000
    
    class User,Admin entity
    class P1,P2,P3,P4,P5,P6 process
    class DS1,DS2,DS3,DS4,DS5,DS6 datastore
```

### Level 1 DFD - Detailed Text Representation

```
┌──────────┐
│   USER   │
└─────┬────┘
      │
      ├─────────> Login/Register ──────────┐
      │                                     │
      ├─────────> Browse Products ─────────┼──────┐
      │                                     │      │
      ├─────────> Add/Update Cart ─────────┼──────┼──────┐
      │                                     │      │      │
      ├─────────> Checkout ────────────────┼──────┼──────┼──────┐
      │                                     │      │      │      │
      └─────────> Chat Message ────────────┼──────┼──────┼──────┼──────┐
                                            ▼      ▼      ▼      ▼      ▼
                                         ┌─────┬─────┬─────┬─────┬─────┐
                                         │ 1.0 │ 2.0 │ 3.0 │ 4.0 │ 5.0 │
                                         │Auth │Prod │Cart │Order│Chat │
                                         │     │Mgmt │Mgmt │Proc │Bot  │
                                         └──┬──┴──┬──┴──┬──┴──┬──┴──┬──┘
                                            │     │     │     │     │
                                            ▼     ▼     ▼     ▼     ▼
                                          ╱───╲ ╱───╲ ╱───╲ ╱───╲ ╱───╲ ╱───╲
                                         │ D1  │ D2  │ D3  │ D4  │ D5  │ D6  │
                                         │Users│Prod │Cart │Order│Order│Chat │
                                         │     │     │Items│     │Items│Logs │
                                          ╲───╱ ╲───╱ ╲───╱ ╲───╱ ╲───╱ ╲───╱
                                                         ▲
                                                         │
┌──────────┐                                            │
│  ADMIN   │────────> Admin Login ──────────────────────┤
└─────┬────┘                                            │
      │                                                  │
      └─────────> Manage Products/Users ──────> ┌───────┴────┐
                                                 │    6.0     │
                                                 │   Admin    │
                                                 │   Mgmt     │
                                                 └────────────┘
```

---

## Process Descriptions

### Process 1.0 - User Authentication

**Purpose**: Handles user login, registration, and session management

**Inputs**:
- Login credentials (username, password) from User
- Registration details (username, password) from User
- Admin login credentials from Admin

**Outputs**:
- Authentication status to User
- Session ID to User
- Admin status to Admin
- User data to other processes

**Data Stores Used**:
- D1: Users (Read/Write)

**Processing Logic**:
1. Receive login/registration request
2. For registration:
   - Validate input data
   - Hash password using scrypt algorithm
   - Create new user record in D1
   - Generate session ID
3. For login:
   - Verify username exists in D1
   - Compare hashed password
   - Validate admin status (if admin login)
   - Generate session ID
4. Return authentication status and session

---

### Process 2.0 - Product Management

**Purpose**: Handles product catalog display and search functionality

**Inputs**:
- Browse/search requests from User
- Product queries from Chatbot (P5)

**Outputs**:
- Product catalog to User
- Product details to User
- Product information to Cart Management (P3)
- Product information to Order Processing (P4)
- Product information to Chatbot (P5)

**Data Stores Used**:
- D2: Products (Read)

**Processing Logic**:
1. Receive product request
2. Query D2 for products
3. Filter by category if specified
4. Format product data (name, price, image, description)
5. Return product information

---

### Process 3.0 - Shopping Cart Management

**Purpose**: Manages shopping cart operations for both guest and logged-in users

**Inputs**:
- Add to cart request from User
- Update quantity request from User
- Remove item request from User
- Product price from Product Management (P2)
- Session ID from Authentication (P1)

**Outputs**:
- Cart summary to User
- Cart items to Order Processing (P4)
- Cart count to User

**Data Stores Used**:
- D3: Cart Items (Read/Write)
- D2: Products (Read)

**Processing Logic**:
1. Receive cart operation request
2. Identify user by session_id or user_id
3. For add operation:
   - Check if product exists
   - Check if item already in cart
   - If exists, increment quantity
   - If new, create cart item in D3
4. For update operation:
   - Update quantity in D3
   - If quantity = 0, delete item
5. For remove operation:
   - Delete item from D3
6. Calculate cart totals
7. Return cart summary

---

### Process 4.0 - Order Processing

**Purpose**: Handles checkout and order creation

**Inputs**:
- Checkout request from User
- Cart items from Cart Management (P3)
- Product details from Product Management (P2)
- User information from Authentication (P1)

**Outputs**:
- Order confirmation to User
- Order details to Admin Management (P6)

**Data Stores Used**:
- D3: Cart Items (Read/Delete)
- D2: Products (Read)
- D4: Orders (Write)
- D5: Order Items (Write)

**Processing Logic**:
1. Receive checkout request with customer details
2. Retrieve cart items from D3
3. Validate cart is not empty
4. For each cart item:
   - Get current product price from D2
   - Create order item record in D5
5. Calculate total price
6. Create order record in D4 with:
   - Username (or "Guest")
   - Total price
   - Purchase date
7. Clear cart items from D3
8. Return order confirmation with order ID

---

### Process 5.0 - Chatbot Service

**Purpose**: Provides AI-powered customer support through chatbot

**Inputs**:
- Chat message from User
- User information from Authentication (P1)
- Product information from Product Management (P2)

**Outputs**:
- Chat response to User

**Data Stores Used**:
- D6: Chat Logs (Write)
- D1: Users (Read)
- D2: Products (Read)

**Processing Logic**:
1. Receive user message
2. Parse message for keywords and intent
3. Generate appropriate response based on:
   - Greetings → Welcome message
   - Product queries → Product information from D2
   - Pricing → Price range information
   - Shipping → Shipping policy
   - Returns → Return policy
   - Payment → Payment methods
   - Help → Support information
4. If user is logged in, log conversation to D6
5. Return chatbot response

---

### Process 6.0 - Admin Management

**Purpose**: Handles all administrative operations

**Inputs**:
- Product CRUD operations from Admin
- View reports request from Admin
- Delete user request from Admin

**Outputs**:
- Dashboard data to Admin
- Product list to Admin
- User list to Admin
- Order reports to Admin

**Data Stores Used**:
- D1: Users (Read/Delete)
- D2: Products (Read/Write/Delete)
- D4: Orders (Read)

**Processing Logic**:
1. Verify admin authentication
2. For product operations:
   - Create: Add new product to D2
   - Read: Query products from D2
   - Update: Modify product in D2
   - Delete: Remove product from D2
3. For user management:
   - List all users from D1
   - Delete user from D1 (cascade deletes cart items and chat logs)
4. For reports:
   - Query all orders from D4
   - Calculate statistics (total orders, revenue, etc.)
5. Return dashboard data with:
   - Product count
   - User count
   - Order count
   - Recent orders

---

## Data Flow Descriptions

### Data Flows Between External Entities and Processes

| Flow Name | From | To | Description | Data Elements |
|-----------|------|-----|-------------|---------------|
| Login Request | User | P1 | User login credentials | username, password |
| Register Request | User | P1 | New user registration | username, password |
| Authentication Status | P1 | User | Login/register result | success/failure, session_id, user_id |
| Browse Request | User | P2 | Request to view products | category (optional) |
| Product Catalog | P2 | User | List of products | product_id, name, price, image, description, category |
| Add to Cart | User | P3 | Add product to cart | product_id, quantity, session_id |
| Update Cart | User | P3 | Update cart quantity | product_id, quantity, session_id |
| Remove from Cart | User | P3 | Remove item from cart | product_id, session_id |
| Cart Summary | P3 | User | Current cart details | cart_items[], total_price, cart_count |
| Checkout Request | User | P4 | Complete purchase | customer_name, email, address, phone, session_id |
| Order Confirmation | P4 | User | Order receipt | order_id, total_price, order_items[], purchase_date |
| Chat Message | User | P5 | User's chatbot query | message, session_id |
| Chat Response | P5 | User | Chatbot's reply | response_message |
| Admin Login | Admin | P1 | Admin authentication | username, password, is_admin=true |
| Product CRUD | Admin | P6 | Product management | product_details (name, price, description, image, category) |
| Dashboard Data | P6 | Admin | Admin dashboard info | products[], users[], orders[], statistics |

### Data Flows Between Processes

| Flow Name | From | To | Description | Data Elements |
|-----------|------|-----|-------------|---------------|
| Session Info | P1 | P3, P4, P5 | User session details | session_id, user_id, username |
| Product Details | P2 | P3 | Product info for cart | product_id, name, price, image |
| Product Details | P2 | P4 | Product info for orders | product_id, name, price |
| Product Info | P2 | P5 | Product data for chatbot | products[], categories[], price_range |
| Cart Items | P3 | P4 | Cart contents for checkout | cart_items[], session_id |

### Data Flows Between Processes and Data Stores

| Flow Name | From | To | Description | Data Elements |
|-----------|------|-----|-------------|---------------|
| Store User | P1 | D1 | Create new user | username, hashed_password, is_admin |
| Verify User | D1 | P1 | Check login credentials | username, hashed_password, is_admin |
| Query Products | P2 | D2 | Retrieve products | category (optional) |
| Product List | D2 | P2 | Return products | product_id, name, price, description, image, category |
| Store Cart Item | P3 | D3 | Add to cart | user_id, session_id, product_id, quantity |
| Update Cart Item | P3 | D3 | Modify quantity | cart_item_id, quantity |
| Delete Cart Item | P3 | D3 | Remove from cart | cart_item_id |
| Cart Data | D3 | P3 | Current cart items | cart_item_id, product_id, quantity, user_id, session_id |
| Cart Items | D3 | P4 | Cart for checkout | cart_items[], session_id |
| Product Price | D2 | P3, P4 | Current price | product_id, price |
| Create Order | P4 | D4 | Store order | username, product_name, quantity, total_price |
| Create Order Items | P4 | D5 | Store line items | order_id, product_id, quantity, price |
| Clear Cart | P4 | D3 | Delete cart after order | session_id |
| Log Chat | P5 | D6 | Store conversation | user_id, query, bot_response |
| User Info | D1 | P5 | User data for chat | user_id, username |
| Manage Products | P6 | D2 | CRUD operations | product details |
| All Products | D2 | P6 | Product list | all products[] |
| All Users | D1 | P6 | User list | all users[] |
| All Orders | D4 | P6 | Order reports | all orders[] |
| Delete User | P6 | D1 | Remove user | user_id |

---

## Data Store Descriptions

### D1: Users

**Purpose**: Stores user account information

**Accessed By**:
- Process 1.0 (Authentication) - Read/Write
- Process 5.0 (Chatbot) - Read
- Process 6.0 (Admin Management) - Read/Delete

**Data Elements**:
- user_id (Primary Key)
- username
- password (hashed)
- is_admin (boolean)

**Operations**:
- INSERT: New user registration
- SELECT: Login verification, user lookup
- DELETE: Admin removes user
- UPDATE: Password change (future feature)

---

### D2: Products

**Purpose**: Stores product catalog

**Accessed By**:
- Process 2.0 (Product Management) - Read
- Process 3.0 (Cart Management) - Read
- Process 4.0 (Order Processing) - Read
- Process 5.0 (Chatbot) - Read
- Process 6.0 (Admin Management) - Read/Write/Delete

**Data Elements**:
- product_id (Primary Key)
- name
- description
- price
- image (URL)
- category
- created_at

**Operations**:
- INSERT: Admin adds new product
- SELECT: Display products, price lookup
- UPDATE: Admin updates product details
- DELETE: Admin removes product

---

### D3: Cart Items

**Purpose**: Stores shopping cart data

**Accessed By**:
- Process 3.0 (Cart Management) - Read/Write/Delete
- Process 4.0 (Order Processing) - Read/Delete

**Data Elements**:
- cart_item_id (Primary Key)
- user_id (Foreign Key to D1, nullable for guests)
- session_id (for guest carts)
- product_id (Foreign Key to D2)
- quantity
- created_at

**Operations**:
- INSERT: Add item to cart
- SELECT: Retrieve cart contents
- UPDATE: Change quantity
- DELETE: Remove item, clear cart after checkout

---

### D4: Orders

**Purpose**: Stores order header information

**Accessed By**:
- Process 4.0 (Order Processing) - Write
- Process 6.0 (Admin Management) - Read

**Data Elements**:
- order_id (Primary Key)
- username
- product_name
- quantity
- total_price
- purchase_date

**Operations**:
- INSERT: Create new order
- SELECT: Admin views orders, order history

---

### D5: Order Items

**Purpose**: Stores individual order line items

**Accessed By**:
- Process 4.0 (Order Processing) - Write

**Data Elements**:
- order_item_id (Primary Key)
- order_id (Foreign Key to D4)
- product_id (Foreign Key to D2)
- quantity
- price (at time of order)

**Operations**:
- INSERT: Add line items during checkout
- SELECT: View order details

---

### D6: Chat Logs

**Purpose**: Stores chatbot conversation history

**Accessed By**:
- Process 5.0 (Chatbot) - Write

**Data Elements**:
- chat_id (Primary Key)
- user_id (Foreign Key to D1)
- query
- bot_response
- created_at

**Operations**:
- INSERT: Log conversation (logged-in users only)
- SELECT: View chat history (future feature)

---

## Data Dictionary Summary

### Data Elements

| Element Name | Type | Length | Description | Example |
|--------------|------|--------|-------------|---------|
| user_id | Integer | - | Unique user identifier | 1, 2, 3 |
| username | String | 100 | User login name | "admin", "harjani" |
| password | String | 255 | Hashed password | "scrypt:32768:8:1$..." |
| is_admin | Boolean | - | Admin flag | true, false |
| session_id | String | 255 | Session identifier | "a3f2d8e9..." |
| product_id | Integer | - | Unique product identifier | 1, 2, 3 |
| name | String | 100 | Product name | "Wireless Headphones" |
| description | Text | - | Product details | "High-quality wireless..." |
| price | Float | - | Price in INR | 6499.00 |
| image | String | 255 | Image URL | "https://..." |
| category | String | 50 | Product category | "Electronics", "Accessories" |
| cart_item_id | Integer | - | Cart item identifier | 1, 2, 3 |
| quantity | Integer | - | Item quantity | 1, 2, 5 |
| order_id | Integer | - | Order identifier | 1, 2, 3 |
| total_price | Float | - | Total order amount | 15999.00 |
| purchase_date | DateTime | - | Order timestamp | "2025-10-05 10:32:05" |
| query | Text | - | User chat message | "What products do you have?" |
| bot_response | Text | - | Chatbot reply | "Bro, we've got world-class..." |
| created_at | DateTime | - | Record creation time | "2025-10-04 15:09:23" |

---

## System Interfaces

### User Interface Flows

1. **Browse Products** → View Catalog → Add to Cart → Checkout → Order Confirmation
2. **User Registration** → Browse → Login → Shop → Checkout
3. **Chat Support** → Ask Question → Get Response → Continue Shopping

### Admin Interface Flows

1. **Admin Login** → View Dashboard → Manage Products → View Results
2. **Admin Login** → View Orders → Generate Reports
3. **Admin Login** → Manage Users → Delete User

---

## Notes

### Design Decisions

1. **Guest Shopping**: System supports both logged-in users and guest checkout using session_id
2. **Denormalized Orders**: Order table stores username and product_name directly for historical records
3. **Chat Logging**: Only logged-in users' chats are logged (guests excluded)
4. **Cascade Deletes**: Cart items automatically deleted when user or product is deleted
5. **Historical Pricing**: Order_items stores price at time of purchase

### Future Enhancements

1. **Payment Gateway Integration** - Add Process 7.0 for payment processing
2. **Email Notifications** - Add Process 8.0 for order confirmations
3. **Inventory Management** - Track product stock levels
4. **Wishlist Feature** - Add data store D7 for wishlists
5. **Product Reviews** - Add data store D8 for customer reviews
6. **Advanced Analytics** - Enhanced reporting in Admin Management

---

*Last Updated: November 1, 2025*
*Document Version: 1.0*
