"""
Generate ER Diagram for Spark Telcore Database
"""

from graphviz import Digraph
from datetime import datetime

def create_er_diagram():
    """Create a personalized ER diagram for Spark Telcore database"""
    
    # Create a new directed graph
    dot = Digraph(comment='Spark Telcore Database ER Diagram')
    dot.attr(rankdir='TB', splines='ortho', nodesep='1.5', ranksep='1.5')
    dot.attr('node', shape='plaintext')
    
    # Define color scheme - Professional blue/orange theme for Spark Telcore
    primary_color = '#FF6B35'  # Spark orange
    secondary_color = '#004E89'  # Deep blue
    accent_color = '#F7931E'  # Light orange
    text_color = '#1A1A1A'
    
    # Title
    title = f'''<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">
        <TR><TD><FONT POINT-SIZE="24" COLOR="{secondary_color}"><B>⚡ SPARK TELCORE</B></FONT></TD></TR>
        <TR><TD><FONT POINT-SIZE="16" COLOR="{primary_color}"><B>Database ER Diagram</B></FONT></TD></TR>
        <TR><TD><FONT POINT-SIZE="10" COLOR="#666666">Generated: {datetime.now().strftime('%B %d, %Y')}</FONT></TD></TR>
    </TABLE>>'''
    dot.node('title', label=title)
    
    # Users Table
    users_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="{secondary_color}">
        <TR><TD BGCOLOR="{secondary_color}" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>👤 USERS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#E8F4F8"><B>Column</B></TD><TD BGCOLOR="#E8F4F8"><B>Type</B></TD><TD BGCOLOR="#E8F4F8"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">username</TD><TD>VARCHAR(100)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">password</TD><TD>VARCHAR(255)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">is_admin</TD><TD>BOOLEAN</TD><TD>DEFAULT FALSE</TD></TR>
    </TABLE>>'''
    dot.node('users', label=users_table)
    
    # Products Table
    products_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="{primary_color}">
        <TR><TD BGCOLOR="{primary_color}" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>📦 PRODUCTS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#FFE8E0"><B>Column</B></TD><TD BGCOLOR="#FFE8E0"><B>Type</B></TD><TD BGCOLOR="#FFE8E0"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">name</TD><TD>VARCHAR(100)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">description</TD><TD>TEXT</TD><TD>NULL</TD></TR>
        <TR><TD ALIGN="LEFT">price</TD><TD>DECIMAL(10,2)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">image</TD><TD>VARCHAR(255)</TD><TD>NULL</TD></TR>
        <TR><TD ALIGN="LEFT">category</TD><TD>VARCHAR(50)</TD><TD>NULL</TD></TR>
        <TR><TD ALIGN="LEFT">created_at</TD><TD>DATETIME</TD><TD>DEFAULT NOW</TD></TR>
    </TABLE>>'''
    dot.node('products', label=products_table)
    
    # Cart Items Table
    cart_items_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="{accent_color}">
        <TR><TD BGCOLOR="{accent_color}" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>🛒 CART_ITEMS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#FFF5E6"><B>Column</B></TD><TD BGCOLOR="#FFF5E6"><B>Type</B></TD><TD BGCOLOR="#FFF5E6"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">🔗 user_id</TD><TD>INTEGER</TD><TD>FOREIGN KEY (users)</TD></TR>
        <TR><TD ALIGN="LEFT">session_id</TD><TD>VARCHAR(255)</TD><TD>NULL (for guests)</TD></TR>
        <TR><TD ALIGN="LEFT">🔗 product_id</TD><TD>INTEGER</TD><TD>FOREIGN KEY (products)</TD></TR>
        <TR><TD ALIGN="LEFT">quantity</TD><TD>INTEGER</TD><TD>DEFAULT 1</TD></TR>
        <TR><TD ALIGN="LEFT">created_at</TD><TD>DATETIME</TD><TD>DEFAULT NOW</TD></TR>
    </TABLE>>'''
    dot.node('cart_items', label=cart_items_table)
    
    # Orders Table
    orders_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#1B5E20">
        <TR><TD BGCOLOR="#1B5E20" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>📋 ORDERS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#E8F5E9"><B>Column</B></TD><TD BGCOLOR="#E8F5E9"><B>Type</B></TD><TD BGCOLOR="#E8F5E9"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">username</TD><TD>VARCHAR(50)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">product_name</TD><TD>VARCHAR(100)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">quantity</TD><TD>INTEGER</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">total_price</TD><TD>DECIMAL(10,2)</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">purchase_date</TD><TD>DATETIME</TD><TD>DEFAULT NOW</TD></TR>
    </TABLE>>'''
    dot.node('orders', label=orders_table)
    
    # Order Items Table
    order_items_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#388E3C">
        <TR><TD BGCOLOR="#388E3C" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>📝 ORDER_ITEMS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#E8F5E9"><B>Column</B></TD><TD BGCOLOR="#E8F5E9"><B>Type</B></TD><TD BGCOLOR="#E8F5E9"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">🔗 order_id</TD><TD>INTEGER</TD><TD>FOREIGN KEY (orders)</TD></TR>
        <TR><TD ALIGN="LEFT">🔗 product_id</TD><TD>INTEGER</TD><TD>FOREIGN KEY (products)</TD></TR>
        <TR><TD ALIGN="LEFT">quantity</TD><TD>INTEGER</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">price</TD><TD>DECIMAL(10,2)</TD><TD>NOT NULL</TD></TR>
    </TABLE>>'''
    dot.node('order_items', label=order_items_table)
    
    # Chat Logs Table
    chat_logs_table = f'''<<TABLE BORDER="2" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#6A1B9A">
        <TR><TD BGCOLOR="#6A1B9A" COLSPAN="3"><FONT COLOR="white" POINT-SIZE="14"><B>💬 CHAT_LOGS</B></FONT></TD></TR>
        <TR><TD BGCOLOR="#F3E5F5"><B>Column</B></TD><TD BGCOLOR="#F3E5F5"><B>Type</B></TD><TD BGCOLOR="#F3E5F5"><B>Constraint</B></TD></TR>
        <TR><TD ALIGN="LEFT">🔑 id</TD><TD>INTEGER</TD><TD>PRIMARY KEY</TD></TR>
        <TR><TD ALIGN="LEFT">🔗 user_id</TD><TD>INTEGER</TD><TD>FOREIGN KEY (users)</TD></TR>
        <TR><TD ALIGN="LEFT">query</TD><TD>TEXT</TD><TD>NOT NULL</TD></TR>
        <TR><TD ALIGN="LEFT">bot_response</TD><TD>TEXT</TD><TD>NULL</TD></TR>
        <TR><TD ALIGN="LEFT">created_at</TD><TD>DATETIME</TD><TD>DEFAULT NOW</TD></TR>
    </TABLE>>'''
    dot.node('chat_logs', label=chat_logs_table)
    
    # Define relationships with styled edges
    # Users to Cart Items (1:N)
    dot.edge('users', 'cart_items', label='  1:N  ', 
             color=secondary_color, penwidth='2.5', 
             fontcolor=secondary_color, fontsize='11', style='solid',
             headlabel='  many  ', taillabel='  one  ')
    
    # Users to Chat Logs (1:N)
    dot.edge('users', 'chat_logs', label='  1:N  ', 
             color=secondary_color, penwidth='2.5',
             fontcolor=secondary_color, fontsize='11', style='solid')
    
    # Products to Cart Items (1:N)
    dot.edge('products', 'cart_items', label='  1:N  ', 
             color=primary_color, penwidth='2.5',
             fontcolor=primary_color, fontsize='11', style='solid',
             headlabel='  many  ', taillabel='  one  ')
    
    # Products to Order Items (1:N)
    dot.edge('products', 'order_items', label='  1:N  ', 
             color=primary_color, penwidth='2.5',
             fontcolor=primary_color, fontsize='11', style='solid')
    
    # Orders to Order Items (1:N)
    dot.edge('orders', 'order_items', label='  1:N  ', 
             color='#1B5E20', penwidth='2.5',
             fontcolor='#1B5E20', fontsize='11', style='solid',
             headlabel='  many  ', taillabel='  one  ')
    
    # Add legend
    legend = f'''<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="5" CELLPADDING="8" COLOR="#333333">
        <TR><TD BGCOLOR="#F5F5F5" COLSPAN="2"><FONT POINT-SIZE="12"><B>📖 LEGEND</B></FONT></TD></TR>
        <TR><TD ALIGN="LEFT">🔑</TD><TD ALIGN="LEFT">Primary Key</TD></TR>
        <TR><TD ALIGN="LEFT">🔗</TD><TD ALIGN="LEFT">Foreign Key</TD></TR>
        <TR><TD ALIGN="LEFT">1:N</TD><TD ALIGN="LEFT">One-to-Many Relationship</TD></TR>
        <TR><TD ALIGN="LEFT" BGCOLOR="#E8F4F8">Blue</TD><TD ALIGN="LEFT">User-related tables</TD></TR>
        <TR><TD ALIGN="LEFT" BGCOLOR="#FFE8E0">Orange</TD><TD ALIGN="LEFT">Product-related tables</TD></TR>
        <TR><TD ALIGN="LEFT" BGCOLOR="#E8F5E9">Green</TD><TD ALIGN="LEFT">Order-related tables</TD></TR>
        <TR><TD ALIGN="LEFT" BGCOLOR="#F3E5F5">Purple</TD><TD ALIGN="LEFT">Chat-related tables</TD></TR>
    </TABLE>>'''
    dot.node('legend', label=legend)
    
    # Layout adjustments
    dot.edge('title', 'users', style='invis')
    dot.edge('title', 'products', style='invis')
    
    return dot

def main():
    """Generate and save the ER diagram"""
    print("=" * 70)
    print("SPARK TELCORE - ER Diagram Generator")
    print("=" * 70)
    
    try:
        print("\nGenerating ER Diagram...")
        diagram = create_er_diagram()
        
        # Save as PNG
        output_file = 'spark_telcore_er_diagram'
        diagram.render(output_file, format='png', cleanup=True)
        print(f"[OK] ER Diagram saved as: {output_file}.png")
        
        # Also save as PDF for high quality
        diagram.render(output_file + '_pdf', format='pdf', cleanup=True)
        print(f"[OK] ER Diagram saved as: {output_file}_pdf.pdf")
        
        # Save the source code
        diagram.save(output_file + '.gv')
        print(f"[OK] Source code saved as: {output_file}.gv")
        
        print("\n" + "=" * 70)
        print("SUCCESS! Your personalized ER diagram is ready!")
        print("=" * 70)
        print("\nGenerated files:")
        print(f"  1. {output_file}.png (Image)")
        print(f"  2. {output_file}_pdf.pdf (High-quality PDF)")
        print(f"  3. {output_file}.gv (Graphviz source)")
        print("\nTip: Open the PNG or PDF file to view your diagram!")
        print("=" * 70)
        
    except ImportError:
        print("\n[ERROR] 'graphviz' package is not installed!")
        print("\nPlease install it using:")
        print("  pip install graphviz")
        print("\nNote: You also need to install Graphviz system package:")
        print("  - Windows: Download from https://graphviz.org/download/")
        print("  - Add Graphviz to your system PATH after installation")
        print("=" * 70)
    except Exception as e:
        print(f"\n[ERROR] Error generating diagram: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
