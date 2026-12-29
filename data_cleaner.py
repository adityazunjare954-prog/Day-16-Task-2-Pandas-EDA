
import pandas as pd


def clean_dataset(df):
    """Clean the E-commerce dataset."""

    cleaned = df.copy()

    original_records = len(cleaned)

    # Remove duplicate records
    cleaned = cleaned.drop_duplicates()

    # Convert numerical columns
    numeric_columns = ["price", "stock", "rating", "sales"]

    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(
            cleaned[column], errors="coerce"
        )

    # Replace invalid values with NaN
    cleaned.loc[cleaned["price"] <= 0, "price"] = pd.NA
    cleaned.loc[cleaned["stock"] < 0, "stock"] = pd.NA
    cleaned.loc[
        (cleaned["rating"] < 1) | (cleaned["rating"] > 5),
        "rating"
    ] = pd.NA

    # Clean text columns
    cleaned["product_name"] = (
        cleaned["product_name"].fillna("Unknown").astype(str).str.strip()
    )

    cleaned["category"] = (
        cleaned["category"].fillna("Unknown").astype(str).str.strip()
    )

    # Fill missing numerical values with median
    for column in numeric_columns:
        median_value = cleaned[column].median()
        cleaned[column] = cleaned[column].fillna(median_value)

    # Remove any remaining missing values
    cleaned = cleaned.dropna()

    summary = {
        "original_records": original_records,
        "cleaned_records": len(cleaned),
        "duplicates_removed": original_records - len(cleaned),
        "missing_values_remaining": int(cleaned.isnull().sum().sum())
    }

    return cleaned, summary
