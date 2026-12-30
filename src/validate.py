
import re
from datetime import datetime
from collections import Counter


def validate_customers(customers):
    """
    Validate customer records against defined data quality rules.

    Returns:
        A list of customer records with validation status
        and rejection reasons.
    """

    validated_customers = []

    # Rule 1 and 2: Check missing and duplicate customer IDs
    customer_ids = [
        str(customer.get("customer_id", "")).strip()
        for customer in customers
    ]

    # Count occurrences of each non-empty customer ID
    id_counts = Counter(
        customer_id for customer_id in customer_ids
        if customer_id
    )

    for customer in customers:

        errors = []

        customer_id = str(
            customer.get("customer_id", "")
        ).strip()

        customer_name = str(
            customer.get("customer_name", "")
        ).strip()

        email = str(
            customer.get("email", "")
        ).strip()

        phone = str(
            customer.get("phone", "")
        ).strip()

        age = str(
            customer.get("age", "")
        ).strip()

        purchase_amount = str(
            customer.get("purchase_amount", "")
        ).strip()

        registration_date = str(
            customer.get("registration_date", "")
        ).strip()

        # Rule 1: Customer ID cannot be empty
        if not customer_id:
            errors.append("Missing customer ID")

        # Rule 2: Customer ID must be unique
        elif id_counts[customer_id] > 1:
            errors.append("Duplicate customer ID")

        # Rule 3: Customer name cannot be empty
        if not customer_name:
            errors.append("Missing customer name")

        # Rule 4: Validate email format
        email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        if not re.fullmatch(email_pattern, email):
            errors.append("Invalid email format")

        # Rule 5: Phone must contain exactly 10 digits
        if not re.fullmatch(r"\d{10}", phone):
            errors.append("Invalid phone number")

        # Rule 6: Age must be between 18 and 100
        try:
            age_value = int(age)

            if not 18 <= age_value <= 100:
                errors.append("Age must be between 18 and 100")

        except ValueError:
            errors.append("Age must be a valid integer")

        # Rule 7: Purchase amount cannot be negative
        try:
            amount_value = float(purchase_amount)

            if amount_value < 0:
                errors.append("Negative purchase amount")

        except ValueError:
            errors.append("Invalid purchase amount")

        # Rule 8: Registration date must be YYYY-MM-DD
        try:
            datetime.strptime(
                registration_date, "%Y-%m-%d"
            )

        except ValueError:
            errors.append("Invalid registration date")

        # Determine final validation status
        is_valid = len(errors) == 0

        validated_record = customer.copy()

        validated_record["is_valid"] = is_valid
        validated_record["rejection_reasons"] = errors

        validated_customers.append(validated_record)

    return validated_customers

