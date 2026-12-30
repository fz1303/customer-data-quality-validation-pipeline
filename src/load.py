
import sqlite3
import json
from pathlib import Path


def load_customers(valid_customers, invalid_customers):
    """
    Load valid and invalid customer records into SQLite database.
    """

    # Locate project root directory
    project_root = Path(__file__).resolve().parent.parent

    # Create database folder if it does not exist
    database_folder = project_root / "database"
    database_folder.mkdir(exist_ok=True)

    # Database file path
    database_path = database_folder / "customers.db"

    print("Customer data loading started...")

    # Connect to SQLite database
    connection = sqlite3.connect(database_path)

    try:
        cursor = connection.cursor()

        # Create table for valid customers
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id TEXT PRIMARY KEY,
                customer_name TEXT,
                email TEXT,
                phone TEXT,
                age INTEGER,
                purchase_amount REAL,
                registration_date TEXT
            )
        """)

        # Create table for rejected customers
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rejected_customers (
                rejection_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT,
                customer_name TEXT,
                email TEXT,
                phone TEXT,
                age TEXT,
                purchase_amount TEXT,
                registration_date TEXT,
                rejection_reasons TEXT
            )
        """)

        # Insert valid customer records
        valid_query = """
            INSERT OR REPLACE INTO customers (
                customer_id,
                customer_name,
                email,
                phone,
                age,
                purchase_amount,
                registration_date
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        valid_data = [
            (
                customer["customer_id"],
                customer["customer_name"],
                customer["email"],
                customer["phone"],
                int(customer["age"]),
                float(customer["purchase_amount"]),
                customer["registration_date"]
            )
            for customer in valid_customers
        ]

        cursor.executemany(valid_query, valid_data)

        # Insert invalid customer records
        rejected_query = """
            INSERT INTO rejected_customers (
                customer_id,
                customer_name,
                email,
                phone,
                age,
                purchase_amount,
                registration_date,
                rejection_reasons
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        rejected_data = [
            (
                customer.get("customer_id", ""),
                customer.get("customer_name", ""),
                customer.get("email", ""),
                customer.get("phone", ""),
                customer.get("age", ""),
                customer.get("purchase_amount", ""),
                customer.get("registration_date", ""),
                json.dumps(customer.get("rejection_reasons", []))
            )
            for customer in invalid_customers
        ]

        cursor.executemany(rejected_query, rejected_data)

        # Save changes
        connection.commit()

        print(f"Valid records loaded: {len(valid_data)}")
        print(f"Rejected records loaded: {len(rejected_data)}")
        print("Database loading completed successfully.")

        return {
            "valid_loaded": len(valid_data),
            "rejected_loaded": len(rejected_data),
            "database_path": str(database_path)
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
