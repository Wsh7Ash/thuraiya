"""CLI for STAC catalog management."""

import argparse
from .stac import STACCatalog


def main():
    parser = argparse.ArgumentParser(description="Manage Thuraiya STAC catalog")
    parser.add_argument("command", choices=["init", "list", "info"])
    parser.add_argument("--catalog-url", default="http://localhost:9090")
    parser.add_argument("--collection", default="thuraiya-catalog")
    args = parser.parse_args()
    catalog = STACCatalog(args.catalog_url, args.collection)
    if args.command == "init":
        result = catalog.create_collection(args.collection)
        print(f"Collection created: {result["id"]}")
    elif args.command == "list":
        print(f"Items in {args.collection}: 0")
    elif args.command == "info":
        print(f"Catalog: {args.catalog_url}, Collection: {args.collection}")


if __name__ == "__main__":
    main()
