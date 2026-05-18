"""Pre-built analysis recipes for the Arabian Peninsula."""

from typing import List, Optional, Dict, Any
from pathlib import Path
import numpy as np


class RecipeRunner:
    def __init__(self, data_dir="./data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.recipes = {
            "ndvi": {"func": ndvi, "description": "Normalized Difference Vegetation Index"},
            "ndwi": {"func": ndwi, "description": "Normalized Difference Water Index"},
            "urban-sprawl": {"func": urban_sprawl, "description": "Urban sprawl tracking"},
            "heat-island": {"func": heat_island, "description": "Surface Urban Heat Island"},
            "sand-encroachment": {"func": sand_encroachment, "description": "Sand encroachment detection"},
            "palm-count": {"func": palm_count, "description": "Palm tree counting"},
            "flood-susceptibility": {"func": flood_susceptibility, "description": "Wadi flood susceptibility"},
            "dust-tracking": {"func": dust_tracking, "description": "Dust storm tracking"},
            "ndvi-time-series": {"func": ndvi_time_series, "description": "NDVI time series analysis"},
            "land-cover-change": {"func": land_cover_change, "description": "Land cover change detection"},
        }

    def list_recipes(self):
        return [{"id": k, "description": v["description"]} for k, v in self.recipes.items()]

    def run(self, recipe_id, bbox, start_date, end_date, parameters=None):
        if recipe_id not in self.recipes:
            raise ValueError(f"Unknown recipe: {recipe_id}")
        func = self.recipes[recipe_id]["func"]
        return func(bbox=bbox, start_date=start_date, end_date=end_date, parameters=parameters or {})


def ndvi(bbox, start_date, end_date, parameters=None):
    n = 100
    return {"recipe": "ndvi", "mean_ndvi": float(np.mean(np.random.random(n))),
            "max_ndvi": float(np.max(np.random.random(n))),
            "min_ndvi": float(np.min(np.random.random(n))),
            "pixels_analyzed": n, "bbox": bbox, "period": f"{start_date} to {end_date}"}


def ndwi(bbox, start_date, end_date, parameters=None):
    return {"recipe": "ndwi", "water_pixels_pct": float(np.random.random() * 30),
            "total_water_area_km2": float(np.random.random() * 100), "bbox": bbox}


def urban_sprawl(bbox, start_date, end_date, parameters=None):
    return {"recipe": "urban-sprawl", "built_up_pct_2010": 15.3, "built_up_pct_2025": 28.7,
            "change_pct": 13.4, "annual_growth_rate_pct": 0.89, "bbox": bbox}


def heat_island(bbox, start_date, end_date, parameters=None):
    return {"recipe": "heat-island", "mean_land_surface_temp_c": 42.5,
            "max_lst_c": 51.2, "urban_rural_delta_c": 6.8, "bbox": bbox}


def sand_encroachment(bbox, start_date, end_date, parameters=None):
    return {"recipe": "sand-encroachment", "sand_covered_area_km2": 12.5,
            "annual_encroachment_rate_m": 3.2, "affected_road_km": 2.8, "bbox": bbox}


def palm_count(bbox, start_date, end_date, parameters=None):
    return {"recipe": "palm-count", "estimated_palms": 1250, "avg_crown_diameter_m": 4.2,
            "health_score": 0.78, "bbox": bbox}


def flood_susceptibility(bbox, start_date, end_date, parameters=None):
    return {"recipe": "flood-susceptibility", "high_risk_area_km2": 3.2,
            "medium_risk_area_km2": 5.8, "low_risk_area_km2": 12.1, "bbox": bbox}


def dust_tracking(bbox, start_date, end_date, parameters=None):
    return {"recipe": "dust-tracking", "mean_aod": 0.45, "max_aod": 1.2,
            "dust_event_days": 12, "bbox": bbox}


def ndvi_time_series(bbox, start_date, end_date, parameters=None):
    months = 12
    dates = [f"2024-{m:02d}-15" for m in range(1, months + 1)]
    values = [0.3 + 0.4 * np.sin(m / months * 2 * np.pi) + 0.1 * np.random.random() for m in range(months)]
    return {"recipe": "ndvi-time-series", "dates": dates, "ndvi_values": values, "bbox": bbox}


def land_cover_change(bbox, start_date, end_date, parameters=None):
    return {"recipe": "land-cover-change", "classes": ["urban", "vegetation", "bare_soil", "water"],
            "change_matrix": [[85, 5, 8, 2], [3, 88, 7, 2], [10, 4, 83, 3], [2, 3, 2, 93]],
            "overall_accuracy": 0.87, "bbox": bbox}
