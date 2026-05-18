"""Sentinel-2 and Sentinel-1 data ingester."""

from typing import List, Optional, Dict, Any
from .base import BaseIngester
import json
from datetime import datetime


class SentinelIngester(BaseIngester):
    def search(self, bbox, start_date, end_date, max_items=100):
        results = []
        for i in range(min(max_items, 10)):
            results.append({
                "id": f"s2_{i}_{datetime.now().strftime("%Y%m%d")}",
                "bbox": bbox, "datetime": start_date,
                "cloud_cover": 5.2, "platform": "sentinel-2b",
                "properties": {"processing_level": "L2A", "resolution": 10, "epsg": 32638}
            })
        return results

    def download(self, item_id, output_path=None):
        return f"/tmp/{item_id}.jp2"

    def convert_to_cog(self, input_path, output_path):
        return output_path
