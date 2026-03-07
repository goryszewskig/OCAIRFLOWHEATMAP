"""Airflow plugin for schedule heatmap visualization.

This module provides a FastAPI-based web interface for viewing Airflow DAG
scheduling patterns and insights through a heatmap visualization.
"""

from __future__ import annotations

import mimetypes
from pathlib import Path

from airflow.plugins_manager import AirflowPlugin
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from starlette.responses import RedirectResponse

from airflow_schedule_heatmap_plugin.api import router as api_router

# Register custom MIME types for JavaScript files
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/javascript", ".mjs")
mimetypes.add_type("application/javascript", ".cjs")

# Initialize FastAPI application
app = FastAPI(title="Airflow Schedule Heatmap")

# Include API router
app.include_router(api_router)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Path to frontend build directory
DIST_DIR = Path(__file__).parent / "dist"


@app.get("/")
def root() -> RedirectResponse:
    """Redirect root path to UI endpoint."""
    return RedirectResponse(url="/smart-scheduling/ui/")


@app.get("/ui")
@app.get("/ui/")
def ui_index() -> FileResponse:
    """Serve the main UI index page.

    Returns:
        FileResponse: The index.html file.

    Raises:
        HTTPException: If frontend build is not found.
    """
    index_path = DIST_DIR / "index.html"
    if not index_path.exists():
        raise HTTPException(
            status_code=500,
            detail=(
                "Frontend build not found. Copy your React dist/ contents into "
                "airflow_schedule_heatmap_plugin/dist/."
            ),
        )
    return FileResponse(index_path)


@app.get("/ui/{requested_path:path}")
def ui_files(requested_path: str) -> FileResponse:
    """Serve UI files with fallback to index.html for client-side routing.

    Args:
        requested_path: The requested file path.

    Returns:
        FileResponse: The requested file or index.html for client-side routing.

    Raises:
        HTTPException: If frontend build is not found.
    """
    file_path = DIST_DIR / requested_path
    if file_path.exists() and file_path.is_file():
        return FileResponse(file_path)

    index_path = DIST_DIR / "index.html"
    if index_path.exists():
        return FileResponse(index_path)

    raise HTTPException(
        status_code=500,
        detail=(
            "Frontend build not found. Copy your React dist/ contents into "
            "airflow_schedule_heatmap_plugin/dist/."
        ),
    )


class SmartSchedulingPlugin(AirflowPlugin):
    """Airflow plugin for smart scheduling heatmap visualization."""

    name = "smart_scheduling_plugin"

    fastapi_apps = [
        {
            "app": app,
            "url_prefix": "/smart-scheduling",
            "name": "Smart Scheduling",
        }
    ]

    external_views = [
        {
            "name": "Schedule Insights",
            "href": "/smart-scheduling/ui/",
            "destination": "nav",
            "url_route": "smart-scheduling",
            "category": "browse",
        }
    ]
