
import pandas as pd
import numpy as np
import os


def generate_dataset(records=20000, output_file="data/ecommerce_products.csv", seed=42):
    """Generate a messy E-commerce dataset."""

    np.random.seed(seed)

    categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]
    products = [
        "Laptop", "Mobile", "T-Shirt", "Shoes",
        "Book", "Chair", "Watch", "Headphones"
    ]

    data = {
        "product_id": range(1, records + 1),
        "product_name": np.random.choice(products, records),
        "category": np.random.choice(categories, records),
        "price": np.random.uniform(100, 50000, records).round(2),
        "stock": np.random.randint(0, 500, records),
        "rating": np.random.uniform(1, 5, records).round(1),
        "sales": np.random.randint(0, 1000, records)
    }

    df = pd.DataFrame(data)

    # Introduce missing values
    for column in ["product_name", "category", "price", "rating"]:
        indexes = np.random.choice(
            df.index, size=int(records * 0.05), replace=False
        )
        df.loc[indexes, column] = np.nan

    # Introduce duplicate records
    duplicates = df.sample(frac=0.02, random_state=seed)
    df = pd.concat([df, duplicates], ignore_index=True)

    # Introduce invalid values
    df.loc[0, "price"] = -100
    df.loc[1, "stock"] = -5
    df.loc[2, "rating"] = 8

    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    df.to_csv(output_file, index=False)

    return df


if __name__ == "__main__":
    dataset = generate_dataset()
    print("Dataset generated successfully!")
    print("Total records:", len(dataset))
    print(dataset.head())
