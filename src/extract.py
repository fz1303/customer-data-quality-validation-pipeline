
import csv
from pathlib import Path


def extract_customers(file_path=None):
    """
    Extract customer records from a CSV file.
    """

    # Locate the project folder
    if file_path is None:
        project_root = Path(__file__).resolve().parent.parent
        file_path = project_root / "data" / "customers.csv"

    print("Customer data extraction started...")

    # Check whether the CSV file exists
    if not Path(file_path).exists():
        raise FileNotFoundError(
            f"Customer data file not found: {file_path}"
        )

    # Read customer records
    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no header.")

        # Required columns
        required_columns = [
            "customer_id",
            "customer_name",
            "email",
            "phone",
            "age",
            "purchase_amount",
            "registration_date"
        ]

        # Check required columns
        missing_columns = [
            column for column in required_columns
            if column not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        customers = list(reader)

    print(f"Total records extracted: {len(customers)}")
    print("Extraction completed successfully.")

    return customers

