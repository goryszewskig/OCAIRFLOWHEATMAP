from fastapi import APIRouter
from airflow_schedule_heatmap_plugin.schedule_service import compute_schedule_distribution

router = APIRouter()


@router.get("/heatmap")
def heatmap(days: int = 14):
    return compute_schedule_distribution(lookahead_days=days)
