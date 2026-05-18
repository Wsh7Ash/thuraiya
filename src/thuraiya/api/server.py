"""FastAPI server for Thuraiya satellite data platform."""

from typing import List, Optional, Dict, Any
import time
import uvicorn
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


class SearchQuery(BaseModel):
    bbox: List[float]
    datetime: Optional[str] = None
    collections: List[str] = ["sentinel-2-l2a"]
    max_items: int = 100


class RecipeRequest(BaseModel):
    recipe: str
    bbox: List[float]
    start_date: str
    end_date: str
    parameters: Dict[str, Any] = {}


def create_app():
    app = FastAPI(title="Thuraiya API", version="0.1.0",
                  description="Open Satellite Data Platform for the Arabian Peninsula")

    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                       allow_methods=["*"], allow_headers=["*"])

    @app.get("/health")
    async def health():
        return {"status": "healthy", "service": "thuraiya", "version": "0.1.0"}

    @app.get("/api/collections")
    async def list_collections():
        return {"collections": ["sentinel-2-l2a", "sentinel-1-grd", "landsat-8-c2-l2", "landsat-9-c2-l2", "modis-mcd43a4"]}

    @app.post("/api/search")
    async def search_imagery(query: SearchQuery):
        return {"type": "FeatureCollection", "features": [], "context": {"returned": 0, "limit": query.max_items}}

    @app.post("/api/recipes/run")
    async def run_recipe(req: RecipeRequest):
        return {"recipe": req.recipe, "status": "queued", "job_id": f"job-{int(time.time())}"}

    @app.get("/api/recipes")
    async def list_recipes():
        recipes = [
            {"id": "ndvi", "name": "NDVI Time Series", "description": "Normalized Difference Vegetation Index over time"},
            {"id": "ndwi", "name": "NDWI Water Index", "description": "Normalized Difference Water Index for water bodies"},
            {"id": "urban-sprawl", "name": "Urban Sprawl Tracking", "description": "Built-up area change detection"},
            {"id": "heat-island", "name": "Heat Island Intensity", "description": "Surface Urban Heat Island mapping"},
            {"id": "sand-encroachment", "name": "Sand Encroachment", "description": "Desert sand movement on roads"},
            {"id": "palm-count", "name": "Palm Farm Counting", "description": "Date palm tree detection and counting"},
            {"id": "dust-tracking", "name": "Dust Storm Tracking", "description": "Aerosol optical depth monitoring"},
            {"id": "flood-susceptibility", "name": "Wadi Flood Susceptibility", "description": "Flash flood risk mapping"},
        ]
        return {"recipes": recipes}

    return app


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    app = create_app()
    uvicorn.run(app, host=args.host, port=args.port, workers=args.workers)


if __name__ == "__main__":
    main()
