
import pandas as pd


REQUIRED_COLUMNS = [
    "product_id",
    "product_name",
    "category",
    "price",
    "stock",
    "rating",
    "sales"
]


def validate_dataset(df):
    """Validate E-commerce dataset."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame")

    if df.empty:
        raise ValueError("Dataset cannot be empty")

    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if (df["price"] <= 0).any():
        raise ValueError("Price must be positive")

    if (df["stock"] < 0).any():
        raise ValueError("Stock cannot be negative")

    if not df["rating"].between(1, 5).all():
        raise ValueError("Rating must be between 1 and 5")

    return True
