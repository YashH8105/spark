"""
Database Structure Inspector
This script will show the structure of your existing tables
"""

from app import app, db
from sqlalchemy import inspect, text

def inspect_database():
    """Inspect existing database structure"""
    
    with app.app_context():
        print("=" * 70)
        print("INSPECTING SPARK DATABASE")
        print("=" * 70)
        
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        print(f"\nFound {len(tables)} tables: {', '.join(tables)}\n")
        
        for table in tables:
            print(f"\n{'='*70}")
            print(f"TABLE: {table}")
            print(f"{'='*70}")
            
            # Get columns
            columns = inspector.get_columns(table)
            print("\nColumns:")
            for col in columns:
                nullable = "NULL" if col['nullable'] else "NOT NULL"
                default = f", DEFAULT: {col['default']}" if col['default'] else ""
                print(f"  - {col['name']:20} {str(col['type']):20} {nullable}{default}")
            
            # Get primary keys
            pk = inspector.get_pk_constraint(table)
            if pk['constrained_columns']:
                print(f"\nPrimary Key: {', '.join(pk['constrained_columns'])}")
            
            # Get foreign keys
            fks = inspector.get_foreign_keys(table)
            if fks:
                print("\nForeign Keys:")
                for fk in fks:
                    print(f"  - {fk['constrained_columns']} -> {fk['referred_table']}.{fk['referred_columns']}")
            
            # Get row count
            try:
                result = db.session.execute(text(f"SELECT COUNT(*) as count FROM {table}"))
                count = result.scalar()
                print(f"\nTotal Records: {count}")
                
                # Show sample data
                if count > 0:
                    print("\nSample Data (first 3 rows):")
                    result = db.session.execute(text(f"SELECT * FROM {table} LIMIT 3"))
                    rows = result.fetchall()
                    for i, row in enumerate(rows, 1):
                        print(f"\n  Row {i}:")
                        for key, value in row._mapping.items():
                            # Truncate long values
                            str_value = str(value)
                            if len(str_value) > 50:
                                str_value = str_value[:50] + "..."
                            print(f"    {key}: {str_value}")
            except Exception as e:
                print(f"\nError reading data: {e}")
        
        print(f"\n{'='*70}")
        print("INSPECTION COMPLETE")
        print(f"{'='*70}\n")

if __name__ == '__main__':
    try:
        inspect_database()
        print("\nThis information will help map your existing tables to the app.")
        print("Share the output above to customize the models.")
    except Exception as e:
        print(f"\nError: {e}")
        print("\nPlease ensure:")
        print("  1. MySQL server is running on port 3308")
        print("  2. Database 'spark' is accessible")
        print("  3. Credentials in config.py are correct")
