
from src.transform import separate_customer_records


def test_separate_valid_and_invalid_records():

    validated_customers = [
        {
            "customer_id": "C001",
            "customer_name": "Aarav",
            "is_valid": True,
            "rejection_reasons": []
        },
        {
            "customer_id": "C002",
            "customer_name": "Diya",
            "is_valid": False,
            "rejection_reasons": ["Invalid email format"]
        }
    ]

    result = separate_customer_records(validated_customers)

    assert len(result["valid_customers"]) == 1
    assert len(result["invalid_customers"]) == 1

    assert "is_valid" not in result["valid_customers"][0]

    assert (
        "Invalid email format"
        in result["invalid_customers"][0]["rejection_reasons"]
    )

    assert result["summary"]["total_records"] == 2
    assert result["summary"]["valid_records"] == 1
    assert result["summary"]["invalid_records"] == 1

