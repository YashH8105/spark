"""
Simple database connection test
"""

import pymysql

print("Testing MySQL Connection to spark database on port 3308...")
print("-" * 60)

try:
    # Test connection
    connection = pymysql.connect(
        host='localhost',
        port=3308,
        user='root',
        password='',
        database='spark'
    )
    
    print("SUCCESS: Connected to MySQL!")
    
    cursor = connection.cursor()
    
    # Show tables
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    
    print(f"\nFound {len(tables)} tables in 'spark' database:")
    for table in tables:
        print(f"  - {table[0]}")
    
    # Count records in each table
    print("\nRecord counts:")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
        count = cursor.fetchone()[0]
        print(f"  - {table[0]}: {count} records")
    
    cursor.close()
    connection.close()
    
    print("\n" + "-" * 60)
    print("Connection test PASSED!")
    print("Your database is ready to use.")
    
except pymysql.err.OperationalError as e:
    print(f"ERROR: Could not connect to database!")
    print(f"Details: {e}")
    print("\nPossible issues:")
    print("  1. MySQL is not running on port 3308")
    print("  2. Database 'spark' does not exist")
    print("  3. Username/password is incorrect")
    print("  4. Port 3308 is not accessible")
    print("\nSolutions:")
    print("  - Start MySQL server")
    print("  - Check if port is correct (3308 or 3306?)")
    print("  - Update credentials in config.py if needed")
    
except Exception as e:
    print(f"UNEXPECTED ERROR: {e}")
