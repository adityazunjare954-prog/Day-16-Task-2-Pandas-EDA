# Design Notes – Pandas EDA Project

## 1. Project Overview
This project generates, cleans, validates, and analyzes
an E-commerce product dataset using Python and Pandas.

## 2. Technologies Used
- Python
- Pandas
- NumPy
- Pytest
- Coverage

## 3. Dataset Design
- Generated 20,000 original product records.
- Added missing values to selected columns.
- Introduced duplicate records.
- Introduced invalid prices, stock values, and ratings.

## 4. Data Cleaning
- Removed duplicate records.
- Replaced missing text values with Unknown.
- Replaced missing numerical values with median values.
- Corrected invalid numerical values.

## 5. Data Analysis
- Total product count.
- Average product price.
- Average product rating.
- Total sales and stock.
- Category-wise analysis.
- Top 10 selling products.

## 6. Validation
The validation module checks required columns,
empty datasets, prices, stock, and product ratings.

## 7. Testing
The project contains 20 automated tests.
All 20 tests passed.

## 8. Code Coverage
Overall code coverage achieved: 92%.