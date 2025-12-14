"""
Generate Interactive HTML ER Diagram for Spark Telcore Database
No external dependencies required!
"""

from datetime import datetime

def generate_html_er_diagram():
    """Generate a beautiful interactive HTML ER diagram"""
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spark Telcore - Database ER Diagram</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 3px solid #FF6B35;
        }}
        
        .header h1 {{
            color: #004E89;
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header .spark {{
            color: #FF6B35;
            font-size: 3em;
        }}
        
        .header p {{
            color: #666;
            font-size: 1.1em;
        }}
        
        .timestamp {{
            color: #999;
            font-size: 0.9em;
            margin-top: 10px;
        }}
        
        .diagram-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 30px;
            margin-top: 30px;
        }}
        
        .table-card {{
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            border: 2px solid transparent;
        }}
        
        .table-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }}
        
        .table-header {{
            color: white;
            padding: 20px;
            font-size: 1.3em;
            font-weight: bold;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        
        .table-header .icon {{
            font-size: 1.5em;
        }}
        
        .users-table {{ border-color: #004E89; }}
        .users-table .table-header {{ background: linear-gradient(135deg, #004E89 0%, #1565C0 100%); }}
        
        .products-table {{ border-color: #FF6B35; }}
        .products-table .table-header {{ background: linear-gradient(135deg, #FF6B35 0%, #F7931E 100%); }}
        
        .cart-table {{ border-color: #F7931E; }}
        .cart-table .table-header {{ background: linear-gradient(135deg, #F7931E 0%, #FFB142 100%); }}
        
        .orders-table {{ border-color: #1B5E20; }}
        .orders-table .table-header {{ background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 100%); }}
        
        .order-items-table {{ border-color: #388E3C; }}
        .order-items-table .table-header {{ background: linear-gradient(135deg, #388E3C 0%, #43A047 100%); }}
        
        .chat-table {{ border-color: #6A1B9A; }}
        .chat-table .table-header {{ background: linear-gradient(135deg, #6A1B9A 0%, #8E24AA 100%); }}
        
        .table-body {{
            padding: 20px;
        }}
        
        .column {{
            display: flex;
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
            align-items: center;
            gap: 10px;
        }}
        
        .column:last-child {{
            border-bottom: none;
        }}
        
        .column-name {{
            flex: 1;
            font-weight: 600;
            color: #333;
        }}
        
        .column-type {{
            color: #666;
            font-size: 0.9em;
            background: #f5f5f5;
            padding: 4px 10px;
            border-radius: 5px;
        }}
        
        .column-constraint {{
            color: #FF6B35;
            font-size: 0.85em;
            font-weight: bold;
        }}
        
        .pk {{
            color: #FF6B35;
            font-weight: bold;
            margin-right: 5px;
        }}
        
        .fk {{
            color: #004E89;
            font-weight: bold;
            margin-right: 5px;
        }}
        
        .relationships {{
            margin-top: 40px;
            padding: 30px;
            background: #f8f9fa;
            border-radius: 15px;
        }}
        
        .relationships h2 {{
            color: #004E89;
            margin-bottom: 20px;
            font-size: 1.8em;
        }}
        
        .relationship {{
            display: flex;
            align-items: center;
            padding: 15px;
            background: white;
            margin-bottom: 15px;
            border-radius: 10px;
            border-left: 4px solid #FF6B35;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        }}
        
        .relationship .from {{
            font-weight: bold;
            color: #004E89;
            flex: 1;
        }}
        
        .relationship .arrow {{
            font-size: 1.5em;
            color: #FF6B35;
            margin: 0 15px;
        }}
        
        .relationship .to {{
            font-weight: bold;
            color: #1B5E20;
            flex: 1;
            text-align: right;
        }}
        
        .relationship .type {{
            background: #FF6B35;
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            margin: 0 15px;
            font-weight: bold;
        }}
        
        .legend {{
            margin-top: 30px;
            padding: 25px;
            background: linear-gradient(135deg, #E8F4F8 0%, #F3E5F5 100%);
            border-radius: 15px;
            border: 2px solid #004E89;
        }}
        
        .legend h3 {{
            color: #004E89;
            margin-bottom: 15px;
            font-size: 1.5em;
        }}
        
        .legend-item {{
            display: flex;
            align-items: center;
            padding: 10px 0;
            gap: 15px;
        }}
        
        .legend-icon {{
            font-weight: bold;
            font-size: 1.2em;
            width: 40px;
        }}
        
        .legend-desc {{
            color: #555;
        }}
        
        @media (max-width: 768px) {{
            .diagram-container {{
                grid-template-columns: 1fr;
            }}
            
            .relationship {{
                flex-direction: column;
                text-align: center;
            }}
            
            .relationship .to {{
                text-align: center;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><span class="spark">⚡</span> SPARK TELCORE</h1>
            <p>Database Entity-Relationship Diagram</p>
            <p class="timestamp">Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
        </div>
        
        <div class="diagram-container">
            <!-- Users Table -->
            <div class="table-card users-table">
                <div class="table-header">
                    <span class="icon">👤</span>
                    <span>USERS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="column-name">username</span>
                        <span class="column-type">VARCHAR(100)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">password</span>
                        <span class="column-type">VARCHAR(255)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">is_admin</span>
                        <span class="column-type">BOOLEAN</span>
                        <span class="column-constraint">DEFAULT FALSE</span>
                    </div>
                </div>
            </div>
            
            <!-- Products Table -->
            <div class="table-card products-table">
                <div class="table-header">
                    <span class="icon">📦</span>
                    <span>PRODUCTS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="column-name">name</span>
                        <span class="column-type">VARCHAR(100)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">description</span>
                        <span class="column-type">TEXT</span>
                    </div>
                    <div class="column">
                        <span class="column-name">price</span>
                        <span class="column-type">DECIMAL(10,2)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">image</span>
                        <span class="column-type">VARCHAR(255)</span>
                    </div>
                    <div class="column">
                        <span class="column-name">category</span>
                        <span class="column-type">VARCHAR(50)</span>
                    </div>
                    <div class="column">
                        <span class="column-name">created_at</span>
                        <span class="column-type">DATETIME</span>
                        <span class="column-constraint">DEFAULT NOW</span>
                    </div>
                </div>
            </div>
            
            <!-- Cart Items Table -->
            <div class="table-card cart-table">
                <div class="table-header">
                    <span class="icon">🛒</span>
                    <span>CART_ITEMS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="fk">🔗</span>
                        <span class="column-name">user_id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">FK → users</span>
                    </div>
                    <div class="column">
                        <span class="column-name">session_id</span>
                        <span class="column-type">VARCHAR(255)</span>
                        <span class="column-constraint">For guests</span>
                    </div>
                    <div class="column">
                        <span class="fk">🔗</span>
                        <span class="column-name">product_id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">FK → products</span>
                    </div>
                    <div class="column">
                        <span class="column-name">quantity</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">DEFAULT 1</span>
                    </div>
                    <div class="column">
                        <span class="column-name">created_at</span>
                        <span class="column-type">DATETIME</span>
                    </div>
                </div>
            </div>
            
            <!-- Orders Table -->
            <div class="table-card orders-table">
                <div class="table-header">
                    <span class="icon">📋</span>
                    <span>ORDERS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="column-name">username</span>
                        <span class="column-type">VARCHAR(50)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">product_name</span>
                        <span class="column-type">VARCHAR(100)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">quantity</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">total_price</span>
                        <span class="column-type">DECIMAL(10,2)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">purchase_date</span>
                        <span class="column-type">DATETIME</span>
                        <span class="column-constraint">DEFAULT NOW</span>
                    </div>
                </div>
            </div>
            
            <!-- Order Items Table -->
            <div class="table-card order-items-table">
                <div class="table-header">
                    <span class="icon">📝</span>
                    <span>ORDER_ITEMS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="fk">🔗</span>
                        <span class="column-name">order_id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">FK → orders</span>
                    </div>
                    <div class="column">
                        <span class="fk">🔗</span>
                        <span class="column-name">product_id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">FK → products</span>
                    </div>
                    <div class="column">
                        <span class="column-name">quantity</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">price</span>
                        <span class="column-type">DECIMAL(10,2)</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                </div>
            </div>
            
            <!-- Chat Logs Table -->
            <div class="table-card chat-table">
                <div class="table-header">
                    <span class="icon">💬</span>
                    <span>CHAT_LOGS</span>
                </div>
                <div class="table-body">
                    <div class="column">
                        <span class="pk">🔑</span>
                        <span class="column-name">id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">PRIMARY KEY</span>
                    </div>
                    <div class="column">
                        <span class="fk">🔗</span>
                        <span class="column-name">user_id</span>
                        <span class="column-type">INTEGER</span>
                        <span class="column-constraint">FK → users</span>
                    </div>
                    <div class="column">
                        <span class="column-name">query</span>
                        <span class="column-type">TEXT</span>
                        <span class="column-constraint">NOT NULL</span>
                    </div>
                    <div class="column">
                        <span class="column-name">bot_response</span>
                        <span class="column-type">TEXT</span>
                    </div>
                    <div class="column">
                        <span class="column-name">created_at</span>
                        <span class="column-type">DATETIME</span>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Relationships Section -->
        <div class="relationships">
            <h2>🔗 Table Relationships</h2>
            
            <div class="relationship">
                <span class="from">👤 USERS</span>
                <span class="type">1:N</span>
                <span class="arrow">→</span>
                <span class="to">🛒 CART_ITEMS</span>
            </div>
            
            <div class="relationship">
                <span class="from">👤 USERS</span>
                <span class="type">1:N</span>
                <span class="arrow">→</span>
                <span class="to">💬 CHAT_LOGS</span>
            </div>
            
            <div class="relationship">
                <span class="from">📦 PRODUCTS</span>
                <span class="type">1:N</span>
                <span class="arrow">→</span>
                <span class="to">🛒 CART_ITEMS</span>
            </div>
            
            <div class="relationship">
                <span class="from">📦 PRODUCTS</span>
                <span class="type">1:N</span>
                <span class="arrow">→</span>
                <span class="to">📝 ORDER_ITEMS</span>
            </div>
            
            <div class="relationship">
                <span class="from">📋 ORDERS</span>
                <span class="type">1:N</span>
                <span class="arrow">→</span>
                <span class="to">📝 ORDER_ITEMS</span>
            </div>
        </div>
        
        <!-- Legend -->
        <div class="legend">
            <h3>📖 Legend</h3>
            <div class="legend-item">
                <span class="legend-icon pk">🔑</span>
                <span class="legend-desc"><strong>Primary Key</strong> - Unique identifier for each record</span>
            </div>
            <div class="legend-item">
                <span class="legend-icon fk">🔗</span>
                <span class="legend-desc"><strong>Foreign Key</strong> - Reference to another table's primary key</span>
            </div>
            <div class="legend-item">
                <span class="legend-icon">1:N</span>
                <span class="legend-desc"><strong>One-to-Many</strong> - A single record can relate to multiple records in another table</span>
            </div>
        </div>
    </div>
</body>
</html>"""
    
    return html_content

def main():
    """Generate and save the HTML ER diagram"""
    print("=" * 70)
    print("SPARK TELCORE - Interactive HTML ER Diagram Generator")
    print("=" * 70)
    
    try:
        print("\nGenerating interactive ER diagram...")
        html_content = generate_html_er_diagram()
        
        # Save HTML file
        output_file = 'spark_telcore_er_diagram.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n[SUCCESS] ER Diagram generated successfully!")
        print(f"\nOutput file: {output_file}")
        print("\n" + "=" * 70)
        print("How to view:")
        print("  1. Open the file in your web browser")
        print("  2. The diagram is fully interactive and responsive")
        print("  3. Hover over tables to see animations")
        print("=" * 70)
        
        # Try to open in browser
        import webbrowser
        import os
        file_path = os.path.abspath(output_file)
        webbrowser.open('file://' + file_path)
        print("\n[INFO] Opening diagram in your default browser...")
        
    except Exception as e:
        print(f"\n[ERROR] Error generating diagram: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
