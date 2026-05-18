"""Base ingester class for satellite data."""

from typing import List, Optional, Dict, Any
from abc import ABC, abstractmethod
from datetime import datetime
import json
from pathlib import Path


class BaseIngester(ABC):
    def __init__(self, output_dir="./data/raw", s3_endpoint=None, s3_bucket="thuraiya-data"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.s3_endpoint = s3_endpoint
        self.s3_bucket = s3_bucket

    @abstractmethod
    def search(self, bbox: List[float], start_date: str, end_date: str, max_items: int = 100) -> List[Dict]:
        pass

    @abstractmethod
    def download(self, item_id: str, output_path: Optional[str] = None) -> str:
        pass

    @abstractmethod
    def convert_to_cog(self, input_path: str, output_path: str) -> str:
        pass

    def ingest(self, bbox: List[float], start_date: str, end_date: str, max_items: int = 100) -> List[str]:
        items = self.search(bbox, start_date, end_date, max_items)
        cog_paths = []
        for item in items:
            local_path = self.download(item["id"])
            cog_path = self.convert_to_cog(local_path, str(self.output_dir / f"{item["id"]}.tif"))
            cog_paths.append(cog_path)
        return cog_paths
