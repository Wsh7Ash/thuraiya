"""Utility functions for data operations."""

from typing import List, Optional
from datetime import datetime, timedelta
import math


def bbox_to_wkt(bbox: List[float]) -> str:
    xmin, ymin, xmax, ymax = bbox
    return "POLYGON((" + ",".join(f"{xmin} {ymin},{xmax} {ymin},{xmax} {ymax},{xmin} {ymax},{xmin} {ymin}") + "))"


def wkt_to_bbox(wkt: str) -> List[float]:
    import re
    nums = re.findall(r"[-+]?\d*\.?\d+", wkt)
    coords = [float(n) for n in nums]
    xs = coords[0::2]
    ys = coords[1::2]
    return [min(xs), min(ys), max(xs), max(ys)]


def date_range(start: str, end: str, freq: str = "monthly") -> List[str]:
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    delta = timedelta(days=30) if freq == "monthly" else timedelta(days=1)
    dates = []
    current = start_dt
    while current <= end_dt:
        dates.append(current.strftime("%Y-%m-%d"))
        current += delta
    return dates


def download_file(url: str, output_path: str) -> str:
    import urllib.request
    urllib.request.urlretrieve(url, output_path)
    return output_path


def tile_bbox(z: int, x: int, y: int) -> List[float]:
    n = 2 ** z
    lon_left = x / n * 360.0 - 180.0
    lon_right = (x + 1) / n * 360.0 - 180.0
    lat_top = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    lat_bottom = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + 1) / n))))
    return [lon_left, lat_bottom, lon_right, lat_top]


def meters_per_pixel(latitude: float, zoom: int) -> float:
    return 156543.03 * math.cos(math.radians(latitude)) / (2 ** zoom)
