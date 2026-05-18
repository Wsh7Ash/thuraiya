"""Cloud-Optimized GeoTIFF manager."""

from typing import List, Optional, Dict, Any
from pathlib import Path
import os


class COGManager:
    def __init__(self, storage_path="./data/cogs", s3_endpoint=None, s3_bucket="thuraiya-data"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        self.s3_endpoint = s3_endpoint
        self.s3_bucket = s3_bucket

    def upload(self, local_path, remote_key=None):
        if remote_key is None:
            remote_key = Path(local_path).name
        dest = self.storage_path / remote_key
        import shutil
        shutil.copy2(local_path, dest)
        return str(dest)

    def download(self, remote_key, local_path=None):
        if local_path is None:
            local_path = str(self.storage_path / remote_key)
        import shutil
        src = self.storage_path / remote_key
        if src.exists():
            shutil.copy2(src, local_path)
        return local_path

    def list_cogs(self, prefix=""):
        pattern = f"**/{prefix}*.tif" if prefix else "**/*.tif"
        return [str(p) for p in self.storage_path.glob(pattern)]

    def get_info(self, cog_path):
        import rasterio
        with rasterio.open(cog_path) as src:
            return {"width": src.width, "height": src.height, "crs": str(src.crs),
                    "bounds": list(src.bounds), "count": src.count, "dtypes": [str(d) for d in src.dtypes]}
