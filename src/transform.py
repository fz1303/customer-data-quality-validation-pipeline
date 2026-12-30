
def separate_customer_records(validated_customers):
    """
    Separate customer records into valid and invalid groups.

    Args:
        validated_customers: Records returned by validate.py

    Returns:
        Dictionary containing valid and invalid customer records.
    """

    valid_customers = []
    invalid_customers = []

    # Process every validated customer record
    for customer in validated_customers:

        # Check validation status
        if customer.get("is_valid") is True:

            # Remove internal validation fields
            clean_record = {
                key: value
                for key, value in customer.items()
                if key not in ["is_valid", "rejection_reasons"]
            }

            valid_customers.append(clean_record)

        else:

            # Preserve original customer data and rejection reasons
            rejected_record = customer.copy()

            invalid_customers.append(rejected_record)

    # Calculate record counts
    total_records = len(validated_customers)
    valid_count = len(valid_customers)
    invalid_count = len(invalid_customers)

    # Prepare transformation summary
    summary = {
        "total_records": total_records,
        "valid_records": valid_count,
        "invalid_records": invalid_count
    }

    print("Customer record transformation completed.")
    print("-----------------------------------------")
    print(f"Total records: {total_records}")
    print(f"Valid records: {valid_count}")
    print(f"Invalid records: {invalid_count}")

    return {
        "valid_customers": valid_customers,
        "invalid_customers": invalid_customers,
        "summary": summary
    }
