
import pandas as pd


def perform_analysis(df):
    """Perform exploratory data analysis."""

    if df.empty:
        raise ValueError("Dataset cannot be empty")

    results = {}

    # Basic statistics
    results["total_products"] = int(len(df))
    results["average_price"] = round(float(df["price"].mean()), 2)
    results["average_rating"] = round(float(df["rating"].mean()), 2)
    results["total_sales"] = int(df["sales"].sum())
    results["total_stock"] = int(df["stock"].sum())

    # Category-wise analysis
    category_analysis = (
        df.groupby("category")
        .agg(
            total_products=("product_id", "count"),
            average_price=("price", "mean"),
            total_sales=("sales", "sum"),
            average_rating=("rating", "mean")
        )
        .round(2)
        .reset_index()
    )

    results["category_analysis"] = category_analysis

    # Top selling products
    top_products = (
        df.sort_values("sales", ascending=False)
        [["product_name", "category", "sales", "price"]]
        .head(10)
        .reset_index(drop=True)
    )

    results["top_products"] = top_products

    # Price statistics
    results["price_statistics"] = (
        df["price"].describe().round(2)
    )

    return results


def save_analysis_report(results, output_dir="reports"):
    """Save analysis results as CSV and JSON reports."""

    import os
    import json

    os.makedirs(output_dir, exist_ok=True)

    results["category_analysis"].to_csv(
        f"{output_dir}/category_analysis.csv", index=False
    )

    results["top_products"].to_csv(
        f"{output_dir}/top_products.csv", index=False
    )

    with open(f"{output_dir}/analysis_summary.json", "w") as file:
        summary = {
            key: value for key, value in results.items()
            if not isinstance(value, pd.DataFrame)
            and not isinstance(value, pd.Series)
        }
        summary["price_statistics"] = results["price_statistics"].to_dict()
        json.dump(summary, file, indent=4)

    return True
