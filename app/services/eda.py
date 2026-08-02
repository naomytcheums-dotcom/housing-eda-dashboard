import numpy as np

from app.services.data_loader import get_dataframe


class EDAError(Exception):
    pass


def summary() -> dict:
    df = get_dataframe()
    result = {}
    for column in df.columns:
        series = df[column]
        result[column] = {
            "mean": round(float(series.mean()), 4),
            "std": round(float(series.std()), 4),
            "min": round(float(series.min()), 4),
            "max": round(float(series.max()), 4),
            "median": round(float(series.median()), 4),
        }
    return {"row_count": len(df), "features": result}


def correlation_matrix() -> dict:
    df = get_dataframe()
    corr = df.corr().round(4)
    return {"features": list(corr.columns), "matrix": corr.values.tolist()}


def histogram(feature: str, bins: int = 20) -> dict:
    df = get_dataframe()
    if feature not in df.columns:
        raise EDAError(f"Unknown feature '{feature}'. Available: {list(df.columns)}")
    counts, edges = np.histogram(df[feature], bins=bins)
    return {
        "feature": feature,
        "bin_edges": [round(float(e), 4) for e in edges],
        "counts": counts.tolist(),
    }


def scatter(x: str, y: str, sample: int = 500, seed: int = 42) -> dict:
    df = get_dataframe()
    for feature in (x, y):
        if feature not in df.columns:
            raise EDAError(f"Unknown feature '{feature}'. Available: {list(df.columns)}")
    sampled = df.sample(n=min(sample, len(df)), random_state=seed)
    return {
        "x_feature": x,
        "y_feature": y,
        "points": [{"x": round(float(a), 4), "y": round(float(b), 4)} for a, b in zip(sampled[x], sampled[y])],
    }
