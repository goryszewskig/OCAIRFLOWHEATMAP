"""API routes for schedule heatmap functionality."""

from fastapi import APIRouter

from airflow_schedule_heatmap_plugin.schedule_service import (
    compute_schedule_distribution,
)

router = APIRouter()


@router.get("/heatmap")
def heatmap(days: int = 14):
    """
    Get schedule distribution heatmap data.

    Args:
        days: Number of days to look ahead. Defaults to 14.

    Returns:
        dict: Schedule distribution data for the specified lookahead period.
    """
    return compute_schedule_distribution(lookahead_days=days)
