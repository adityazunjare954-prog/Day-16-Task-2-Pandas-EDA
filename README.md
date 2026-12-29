# Day 16 – Task 2: Pandas Exploratory Data Analysis (EDA)

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a generated E-commerce product dataset using Python, Pandas, and NumPy.

It generates 20,000 original product records, introduces data-quality issues, cleans the dataset, validates records, and produces analysis reports.

## Technologies Used
- Python
- Pandas
- NumPy
- Pytest
- Coverage

## Project Features
- E-commerce dataset generation
- Missing-value handling
- Duplicate removal
- Invalid-data correction
- Dataset validation
- Category-wise analysis
- Top 10 selling products
- CSV and JSON report generation
- Automated unit testing

## Project Structure
```text
Day-16-Task-2-Pandas-EDA/
│
├── data/
├── docs/
│   ├── design_notes.md
│   └── trade_offs.md
├── reports/
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── data_cleaner.py
│   ├── analysis.py
│   └── validators.py
├── tests/
│   ├── __init__.py
│   ├── test_data_generator.py
│   ├── test_data_cleaner.py
│   ├── test_analysis.py
│   └── test_validators.py
├── config.json
├── main.py
├── run.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate and analyze the dataset
```bash
python -c "from src.data_generator import generate_dataset; from src.data_cleaner import clean_dataset; from src.analysis import perform_analysis, save_analysis_report; df = generate_dataset(); cleaned, report = clean_dataset(df); results = perform_analysis(cleaned); save_analysis_report(results); print('Analysis completed!')"
```

### 3. Run automated tests
```bash
pytest -v
```

### 4. Check code coverage
```bash
coverage run -m pytest
coverage report -m
coverage html
```

## Test Results
- Total test cases: 20
- Passed: 20
- Failed: 0
- Code coverage: 92%

## Generated Reports
- `category_analysis.csv`
- `top_products.csv`
- `analysis_summary.json`
- `test-results.xml`
- HTML coverage report

## Author
Aditya Zunjare

## Project Status
Completed successfully.