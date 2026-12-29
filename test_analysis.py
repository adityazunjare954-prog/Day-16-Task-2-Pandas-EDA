
from src.data_generator import generate_dataset
from src.data_cleaner import clean_dataset
from src.analysis import perform_analysis


def get_cleaned_data():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    return cleaned


def test_analysis_total_products():
    results = perform_analysis(get_cleaned_data())
    assert results["total_products"] == 20000


def test_average_price_positive():
    results = perform_analysis(get_cleaned_data())
    assert results["average_price"] > 0


def test_total_sales_positive():
    results = perform_analysis(get_cleaned_data())
    assert results["total_sales"] > 0


def test_top_products_count():
    results = perform_analysis(get_cleaned_data())
    assert len(results["top_products"]) == 10


def test_empty_dataset_error():
    import pandas as pd
    import pytest

    with pytest.raises(ValueError):
        perform_analysis(pd.DataFrame())
