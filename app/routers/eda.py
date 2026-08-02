from fastapi import APIRouter, Depends, HTTPException, Query

from app.auth import require_api_key
from app.schemas import CorrelationResponse, HistogramResponse, ScatterResponse, SummaryResponse
from app.services import eda
from app.services.data_loader import feature_names

router = APIRouter(prefix="/api", tags=["eda"])


@router.get("/features")
async def features() -> list[str]:
    return feature_names()


@router.get("/summary", response_model=SummaryResponse, dependencies=[Depends(require_api_key)])
async def summary() -> SummaryResponse:
    return SummaryResponse(**eda.summary())


@router.get("/correlation", response_model=CorrelationResponse, dependencies=[Depends(require_api_key)])
async def correlation() -> CorrelationResponse:
    return CorrelationResponse(**eda.correlation_matrix())


@router.get("/histogram", response_model=HistogramResponse, dependencies=[Depends(require_api_key)])
async def histogram(feature: str, bins: int = Query(20, ge=5, le=100)) -> HistogramResponse:
    try:
        result = eda.histogram(feature, bins)
    except eda.EDAError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return HistogramResponse(**result)


@router.get("/scatter", response_model=ScatterResponse, dependencies=[Depends(require_api_key)])
async def scatter(x: str, y: str, sample: int = Query(500, ge=10, le=5000)) -> ScatterResponse:
    try:
        result = eda.scatter(x, y, sample)
    except eda.EDAError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return ScatterResponse(**result)


@router.get("/health")
async def health() -> dict:
    return {"status": "ok"}
