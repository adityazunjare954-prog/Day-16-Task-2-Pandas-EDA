# Trade-offs – Pandas EDA Project

## 1. Dataset Generation
Synthetic data was used instead of real customer data.
This makes testing easier and avoids privacy concerns.

## 2. Missing Values
Missing text values are replaced with "Unknown".
Missing numerical values are filled using median values.

## 3. Duplicate Records
Duplicate records are removed to improve data quality.

## 4. Invalid Data
Invalid prices, stock values, and ratings are corrected
by replacing them with missing values before cleaning.

## 5. Performance
Pandas and NumPy were selected because they efficiently
handle tabular data and numerical operations.

## 6. Testing
Pytest was used for automated testing.
The project achieved 92% code coverage.

## 7. Limitations
- Dataset is generated and not real-world data.
- Analysis is limited to the available product fields.
- No graphical dashboard is included.