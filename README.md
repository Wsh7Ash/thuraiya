# Thuraiya - Open Satellite Data Platform for the Arabian Peninsula

<div align="center">

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python)](https://python.org)
[![STAC](https://img.shields.io/badge/STAC-1.0-00A862)](https://stacspec.org)
[![PostGIS](https://img.shields.io/badge/PostGIS-3.3-336791)](https://postgis.net)

</div>

**A regional equivalent of Google Earth Engine, open-source and self-hostable.**

---

## Overview

Thuraiya (ثريا, meaning "Pleiades" in Arabic) is an open-source geospatial platform for satellite imagery analysis focused on the Arabian Peninsula. It provides a Python API, JupyterHub environment, and 20+ pre-built analysis recipes to tackle the region"s most pressing environmental challenges.

## Problem

Climate change, water scarcity, desertification, and urban heat island effects are existential threats across the GCC and Jordan. While Google Earth Engine offers powerful analysis, it has:
- Compute costs that scale with usage
- Vendor lock-in and data residency concerns
- Limited customization for regional environmental models

## Features

- **Multi-Source Ingestion**: Sentinel-1/2, Landsat 8/9, MODIS, and commercial imagery
- **COG Storage**: Cloud-Optimized GeoTIFFs in S3-compatible storage
- **STAC Catalog**: SpatioTemporal Asset Catalog v1.0 compliant metadata
- **Python API**: `import thuraiya` for programmatic access
- **20+ Recipes**: Pre-built analyses for regional environments
- **Local Infrastructure**: Runs on a single server or university cluster
- **Web Dashboard**: React + Deck.gl interactive map visualization

## Analysis Recipes

- Sand encroachment detection on roads
- Wadi flash flood susceptibility mapping
- Palm farm counting and health assessment
- Urban sprawl tracking (Riyadh 2010 vs 2025)
- Heat island intensity mapping
- NDVI time series for agricultural monitoring
- Red Sea coral reef health monitoring
- Desertification rate analysis
- Dust storm tracking and source identification
- Mangrove forest change detection (UAE/KSA coast)
- Crop water requirement estimation
- Solar irradiance mapping for PV potential

## Quick Start

```bash
pip install thuraiya

# Ingest Sentinel-2 data for Kuwait
thuraiya-ingest sentinel2 --bbox 46.5,29.0,48.5,30.5 --start 2024-01-01

# Run an analysis recipe
import thuraiya as ty
import thuraiya.recipes as recipes
ndvi = recipes.ndvi_time_series(bbox=[46.5,29.0,48.5,30.5], start="2024-01-01", end="2024-12-31")
ndvi.plot()
```

## Architecture

```
Satellite Data Sources (Sentinel, Landsat, MODIS)
         |
    [Ingestion Pipeline]
         |
    +----+----+
    |         |
  S3/COG  STAC Catalog
  Storage  (PostGIS)
    |         |
    +----+----+
         |
   [Analysis Engine]
  (xarray/Dask/rasterio)
         |
    +----+----+
    |         |
  Python    Web Dashboard
  API      (React + Deck.gl)
```

## Deployment

```bash
docker-compose up -d
```

This starts: API server, PostGIS database, MinIO storage, STAC catalog, and Jupyter notebooks.

## Project Structure

```
thuraiya/
├── src/thuraiya/
│   ├── api/          # REST API
│   ├── ingest/       # Satellite data ingestion
│   ├── storage/      # COG & STAC management
│   ├── analysis/     # Processing recipes
│   ├── visualization/ # Map rendering
│   └── data/         # Data utilities
├── frontend/         # React + Deck.gl dashboard
├── notebooks/        # Jupyter tutorials
├── configs/          # Configuration files
├── rfcs/             # Design proposals
└── tests/            # Test suite
```
