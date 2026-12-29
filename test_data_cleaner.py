
from src.data_generator import generate_dataset
from src.data_cleaner import clean_dataset


def test_cleaned_dataset_has_20000_records():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert len(cleaned) == 20000


def test_no_missing_values():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert cleaned.isnull().sum().sum() == 0


def test_invalid_prices_removed():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert (cleaned["price"] > 0).all()


def test_valid_ratings():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert cleaned["rating"].between(1, 5).all()


def test_cleaning_summary():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert summary["cleaned_records"] == 20000
