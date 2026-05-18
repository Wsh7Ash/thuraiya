"""CLI for satellite data ingestion."""

import argparse
from .sentinel import SentinelIngester
from .landsat import LandsatIngester
from .modis import MODISIngester


def main():
    parser = argparse.ArgumentParser(description="Ingest satellite data for Thuraiya")
    parser.add_argument("source", choices=["sentinel2", "sentinel1", "landsat8", "landsat9", "modis"])
    parser.add_argument("--bbox", type=float, nargs=4, required=True)
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--max-items", type=int, default=100)
    parser.add_argument("--output", default="./data/raw")
    args = parser.parse_args()

    source_map = {"sentinel2": SentinelIngester, "sentinel1": SentinelIngester,
                  "landsat8": LandsatIngester, "landsat9": LandsatIngester, "modis": MODISIngester}
    ingester = source_map[args.source](output_dir=args.output)
    paths = ingester.ingest(args.bbox, args.start, args.end, args.max_items)
    print(f"Ingested {len(paths)} items")


if __name__ == "__main__":
    main()
