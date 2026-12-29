
from src.data_generator import generate_dataset


def test_generate_20000_records():
    df = generate_dataset()
    assert len(df) == 20400


def test_required_columns():
    df = generate_dataset()
    expected = [
        "product_id", "product_name", "category",
        "price", "stock", "rating", "sales"
    ]
    assert list(df.columns) == expected


def test_dataset_contains_missing_values():
    df = generate_dataset()
    assert df.isnull().sum().sum() > 0


def test_dataset_contains_duplicates():
    df = generate_dataset()
    assert df.duplicated().sum() > 0
