from pydantic import BaseModel


class FeatureStat(BaseModel):
    mean: float
    std: float
    min: float
    max: float
    median: float


class SummaryResponse(BaseModel):
    row_count: int
    features: dict[str, FeatureStat]


class CorrelationResponse(BaseModel):
    features: list[str]
    matrix: list[list[float]]


class HistogramResponse(BaseModel):
    feature: str
    bin_edges: list[float]
    counts: list[int]


class ScatterPoint(BaseModel):
    x: float
    y: float


class ScatterResponse(BaseModel):
    x_feature: str
    y_feature: str
    points: list[ScatterPoint]
