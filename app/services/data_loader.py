"""Loads the real California Housing dataset (StatLib / 1990 US Census,
distributed via scikit-learn) — not synthetic data. 20,640 census block
groups across California, with median house value as the target and 8
numeric features (median income, house age, average rooms, population,
location, etc.).
"""
import pandas as pd
from sklearn.datasets import fetch_california_housing

_df: pd.DataFrame | None = None


def get_dataframe() -> pd.DataFrame:
    global _df
    if _df is None:
        bunch = fetch_california_housing(as_frame=True)
        _df = bunch.frame
    return _df


def feature_names() -> list[str]:
    return list(get_dataframe().columns)
