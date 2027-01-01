
from src.validate import validate_customers


def test_valid_customer():
    customers = [
        {
            "customer_id": "C001",
            "customer_name": "Aarav Sharma",
            "email": "aarav@gmail.com",
            "phone": "9876543210",
            "age": "25",
            "purchase_amount": "1500",
            "registration_date": "2025-01-10"
        }
    ]

    result = validate_customers(customers)

    assert result[0]["is_valid"] is True
    assert result[0]["rejection_reasons"] == []


def test_invalid_email():
    customers = [
        {
            "customer_id": "C002",
            "customer_name": "Diya Mehta",
            "email": "invalid-email",
            "phone": "9876543211",
            "age": "30",
            "purchase_amount": "2000",
            "registration_date": "2025-02-10"
        }
    ]

    result = validate_customers(customers)

    assert result[0]["is_valid"] is False
    assert "Invalid email format" in result[0]["rejection_reasons"]


def test_duplicate_customer_id():
    customers = [
        {
            "customer_id": "C003",
            "customer_name": "Rohan",
            "email": "rohan@gmail.com",
            "phone": "9876543212",
            "age": "28",
            "purchase_amount": "1000",
            "registration_date": "2025-03-10"
        },
        {
            "customer_id": "C003",
            "customer_name": "Mohan",
            "email": "mohan@gmail.com",
            "phone": "9876543213",
            "age": "29",
            "purchase_amount": "1200",
            "registration_date": "2025-03-11"
        }
    ]

    result = validate_customers(customers)

    assert result[0]["is_valid"] is False
    assert result[1]["is_valid"] is False

    assert "Duplicate customer ID" in result[0]["rejection_reasons"]
    assert "Duplicate customer ID" in result[1]["rejection_reasons"]

