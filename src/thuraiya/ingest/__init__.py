"""Satellite data ingestion for Thuraiya."""
from .sentinel import SentinelIngester
from .landsat import LandsatIngester
from .modis import MODISIngester
from .base import BaseIngester
