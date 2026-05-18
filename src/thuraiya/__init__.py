"""Thuraiya - Open Satellite Data Platform for the Arabian Peninsula."""

__version__ = "0.1.0"

from thuraiya.ingest.sentinel import SentinelIngester
from thuraiya.ingest.landsat import LandsatIngester
from thuraiya.ingest.modis import MODISIngester
from thuraiya.storage.cog import COGManager
from thuraiya.storage.stac import STACCatalog
from thuraiya.analysis.recipes import RecipeRunner
