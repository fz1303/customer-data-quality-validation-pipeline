
# Customer Data Quality & Validation Pipeline

## Project Overview

This project implements a Python-based customer data
quality and validation pipeline.

It extracts customer records from CSV files, applies
data quality rules, separates valid and invalid records,
and loads the results into an SQLite database.

## Technology Stack

- Python
- SQLite
- SQL
- Pytest
- Git and GitHub
- VS Code

## Project Architecture

CSV Dataset
    |
    v
Data Extraction
    |
    v
Data Validation
    |
    v
Data Transformation
    |
    +------------------+
    |                  |
    v                  v
Valid Records     Invalid Records
    |                  |
    v                  v
Customers Table   Rejected Customers Table
    |                  |
    +--------+---------+
             |
             v
       SQLite Database

## Data Quality Rules

1. Customer ID must not be empty.
2. Customer ID must be unique.
3. Customer name must not be empty.
4. Email must have a valid format.
5. Phone number must contain exactly 10 digits.
6. Age must be between 18 and 100.
7. Purchase amount must not be negative.
8. Registration date must follow YYYY-MM-DD format.

## Project Structure

- data/: Input customer dataset
- src/: Python source code
- tests/: Automated unit tests
- reports/: Validation reports (planned)
- database/: SQLite database

## Setup Instructions

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install dependencies:

   python -m pip install -r requirements.txt

5. Run the pipeline:

   python -m src.main

## Run Tests

python -m pytest -v

## Database Tables

### customers
Stores valid customer records.

### rejected_customers
Stores invalid customer records and rejection reasons.

## Project Objective

To demonstrate practical data engineering concepts
including data extraction, data validation, transformation,
SQL data loading, and automated testing.

