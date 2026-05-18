"""MODIS data ingester."""

from typing import List, Optional, Dict, Any
from .base import BaseIngester
from datetime import datetime


class MODISIngester(BaseIngester):
    def search(self, bbox, start_date, end_date, max_items=100):
        results = []
        for i in range(min(max_items, 10)):
            results.append({
                "id": f"mod_{i}_{datetime.now().strftime("%Y%m%d")}",
                "bbox": bbox, "datetime": start_date,
                "platform": "terra", "product": "MCD43A4",
                "properties": {"resolution": 500, "epsg": 4326}
            })
        return results

    def download(self, item_id, output_path=None):
        return f"/tmp/{item_id}.hdf"

    def convert_to_cog(self, input_path, output_path):
        return output_path
