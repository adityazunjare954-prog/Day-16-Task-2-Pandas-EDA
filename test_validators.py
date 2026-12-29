
import pandas as pd
import pytest

from src.data_generator import generate_dataset
from src.data_cleaner import clean_dataset
from src.validators import validate_dataset


def test_valid_dataset():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    assert validate_dataset(cleaned) is True


def test_empty_dataset():
    with pytest.raises(ValueError):
        validate_dataset(pd.DataFrame())


def test_missing_columns():
    df = pd.DataFrame({"product_id": [1]})
    with pytest.raises(ValueError):
        validate_dataset(df)


def test_invalid_price():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    cleaned.loc[cleaned.index[0], "price"] = -10

    with pytest.raises(ValueError):
        validate_dataset(cleaned)


def test_invalid_rating():
    df = generate_dataset()
    cleaned, summary = clean_dataset(df)
    cleaned.loc[cleaned.index[0], "rating"] = 8

    with pytest.raises(ValueError):
        validate_dataset(cleaned)


def test_non_dataframe_input():
    with pytest.raises(TypeError):
        validate_dataset([1, 2, 3])
