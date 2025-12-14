"""
Test database connection
"""

import pymysql
from config import config

def test_connection():
    """Test MySQL connection"""
    
    print("=" * 60)
    print("Testing MySQL Connection")
    print("=" * 60)
    
    # Get database URI from config
    db_uri = config['development'].SQLALCHEMY_DATABASE_URI
    print(f"\nConnection string: {db_uri}")
    
    # Parse connection details
    # Format: mysql+pymysql://username:password@host:port/database
    parts = db_uri.replace('mysql+pymysql://', '').split('@')
    
    if len(parts) == 2:
        user_pass = parts[0].split(':')
        host_db = parts[1].split('/')
        
        username = user_pass[0]
        password = user_pass[1] if len(user_pass) > 1 else ''
        host_port = host_db[0].split(':')
        host = host_port[0]
        port = int(host_port[1]) if len(host_port) > 1 else 3306
        database = host_db[1] if len(host_db) > 1 else ''
        
        print(f"\nConnection details:")
        print(f"  Host: {host}")
        print(f"  Port: {port}")
        print(f"  Database: {database}")
        print(f"  Username: {username}")
        print(f"  Password: {'(empty)' if not password else '***'}")
        
        print(f"\n{'='*60}")
        print("Testing connection...")
        print(f"{'='*60}\n")
        
        try:
            # Test connection without database first
            print("Step 1: Connecting to MySQL server...")
            connection = pymysql.connect(
                host=host,
                port=port,
                user=username,
                password=password
            )
            print("✓ Successfully connected to MySQL server!")
            
            # Check if database exists
            print(f"\nStep 2: Checking if database '{database}' exists...")
            cursor = connection.cursor()
            cursor.execute("SHOW DATABASES")
            databases = [db[0] for db in cursor.fetchall()]
            
            print("\nAvailable databases:")
            for db in databases:
                marker = "✓" if db == database else " "
                print(f"  {marker} {db}")
            
            if database in databases:
                print(f"\n✓ Database '{database}' exists!")
                
                # Try to use the database
                print(f"\nStep 3: Connecting to database '{database}'...")
                cursor.execute(f"USE {database}")
                
                # Show tables
                cursor.execute("SHOW TABLES")
                tables = [table[0] for table in cursor.fetchall()]
                
                print(f"\n✓ Successfully connected to database '{database}'!")
                print(f"\nExisting tables ({len(tables)}):")
                for table in tables:
                    cursor.execute(f"SELECT COUNT(*) FROM {table}")
                    count = cursor.fetchone()[0]
                    print(f"  ✓ {table} ({count} records)")
                
            else:
                print(f"\n✗ Database '{database}' does NOT exist!")
                print(f"\nTo create it, run this command in MySQL:")
                print(f"  CREATE DATABASE {database};")
            
            cursor.close()
            connection.close()
            
            print(f"\n{'='*60}")
            print("Connection test completed successfully!")
            print(f"{'='*60}")
            
        except pymysql.err.OperationalError as e:
            print(f"✗ Connection failed!")
            print(f"\nError: {e}")
            print(f"\nPossible issues:")
            print(f"  1. MySQL server is not running on port {port}")
            print(f"  2. Username or password is incorrect")
            print(f"  3. MySQL server is not accepting connections")
            print(f"  4. Firewall is blocking port {port}")
            
            print(f"\nTroubleshooting:")
            print(f"  - Check if MySQL is running: netstat -an | findstr {port}")
            print(f"  - Verify credentials in config.py")
            print(f"  - Try connecting manually: mysql -u {username} -p -h {host} -P {port}")
            
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
    
    else:
        print("Error parsing database URI")

if __name__ == '__main__':
    try:
        test_connection()
    except Exception as e:
        print(f"\nError: {e}")
        print("\nPlease check your config.py file")
