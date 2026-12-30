
from src.extract import extract_customers
from src.validate import validate_customers
from src.transform import separate_customer_records
from src.load import load_customers


def run_pipeline():

    print("\n====================================")
    print(" CUSTOMER DATA QUALITY PIPELINE")
    print("====================================\n")

    try:

        # STEP 1: Extract customer data
        print("\nSTEP 1: EXTRACTING DATA")

        customers = extract_customers()

        # STEP 2: Validate customer data
        print("\nSTEP 2: VALIDATING DATA")

        validated_customers = validate_customers(customers)

        # STEP 3: Separate valid and invalid records
        print("\nSTEP 3: TRANSFORMING DATA")

        transformed_data = separate_customer_records(
            validated_customers
        )

        valid_customers = transformed_data["valid_customers"]
        invalid_customers = transformed_data["invalid_customers"]

        # STEP 4: Load records into SQLite database
        print("\nSTEP 4: LOADING DATA")

        load_summary = load_customers(
            valid_customers,
            invalid_customers
        )

        # STEP 5: Final pipeline summary
        print("\n====================================")
        print(" PIPELINE EXECUTION SUMMARY")
        print("====================================")

        print(
            f"Total records extracted: "
            f"{len(customers)}"
        )

        print(
            f"Valid records: "
            f"{load_summary['valid_loaded']}"
        )

        print(
            f"Rejected records: "
            f"{load_summary['rejected_loaded']}"
        )

        print(
            f"Database location: "
            f"{load_summary['database_path']}"
        )

        print("\nPipeline executed successfully!")

    except Exception as error:

        print("\nPIPELINE EXECUTION FAILED!")
        print(f"Error: {error}")

        raise


if __name__ == "__main__":
    run_pipeline()

