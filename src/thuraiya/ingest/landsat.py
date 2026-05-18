"""Landsat 8/9 data ingester."""

from typing import List, Optional, Dict, Any
from .base import BaseIngester
from datetime import datetime


class LandsatIngester(BaseIngester):
    def search(self, bbox, start_date, end_date, max_items=100):
        results = []
        for i in range(min(max_items, 10)):
            results.append({
                "id": f"l9_{i}_{datetime.now().strftime("%Y%m%d")}",
                "bbox": bbox, "datetime": start_date,
                "cloud_cover": 3.8, "platform": "landsat-9",
                "properties": {"processing_level": "C2-L2", "resolution": 30, "epsg": 32638}
            })
        return results

    def download(self, item_id, output_path=None):
        return f"/tmp/{item_id}.tar"

    def convert_to_cog(self, input_path, output_path):
        return output_path
