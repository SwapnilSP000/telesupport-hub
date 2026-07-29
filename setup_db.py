import os
import sys
import mysql.connector
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

def setup_database():
    print("🚀 TeleSupport Hub - Database Setup Utility")
    print("------------------------------------------")

    # Read environment configurations
    host = os.environ.get('DB_HOST')
    port = os.environ.get('DB_PORT', '3306')
    user = os.environ.get('DB_USER')
    password = os.environ.get('DB_PASSWORD')
    db_name = os.environ.get('DB_NAME', 'telesupport_db')

    if not all([host, user, password]):
        print("❌ Error: Missing required database connection settings in your environment/.env file.")
        print("Please configure DB_HOST, DB_USER, and DB_PASSWORD.")
        sys.exit(1)

    print(f"Connecting to MySQL server at {host}:{port} as user '{user}'...")
    try:
        # Establish connection without a specific database first
        conn = mysql.connector.connect(
            host=host,
            port=int(port),
            user=user,
            password=password
        )
        cursor = conn.cursor()
        print("✅ Connected successfully to MySQL server.")
    except mysql.connector.Error as err:
        print(f"❌ Connection failed: {err}")
        print("Please verify that your database credentials and host/port configurations are correct.")
        sys.exit(1)

    # Locate schema.sql
    schema_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app', 'database', 'schema.sql')
    if not os.path.exists(schema_path):
        print(f"❌ Error: Schema file not found at {schema_path}")
        sys.exit(1)

    print(f"Reading schema definition from: {schema_path}...")
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    print("Executing schema setup commands...")
    try:
        # Execute multi-statement SQL script
        results = cursor.execute(schema_sql, multi=True)
        # Consume the generator to ensure all statements run
        statement_count = 0
        for result in results:
            statement_count += 1
            if result.with_rows:
                result.fetchall()
        conn.commit()
        print(f"✅ Database schema initialized successfully ({statement_count} SQL statements executed).")
    except mysql.connector.Error as err:
        print(f"❌ Database setup failed: {err}")
        conn.rollback()
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()

    print("------------------------------------------")
    print("🎉 Database setup complete. TeleSupport Hub is ready to run!")

if __name__ == '__main__':
    setup_database()
