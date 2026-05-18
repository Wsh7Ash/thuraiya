"""Tests for Thuraiya."""

import sys; sys.path.insert(0, "src")
from thuraiya.data.utils import bbox_to_wkt, wkt_to_bbox, tile_bbox
from thuraiya.analysis.recipes import RecipeRunner
from thuraiya.storage.cog import COGManager
from thuraiya.storage.stac import STACCatalog


def test_bbox_utils():
    bbox = [46.0, 29.0, 48.0, 30.0]
    wkt = bbox_to_wkt(bbox)
    back = wkt_to_bbox(wkt)
    for a, b in zip(bbox, back):
        assert abs(a - b) < 0.001, f"{a} != {b}"


def test_recipe_runner():
    runner = RecipeRunner()
    recipes = runner.list_recipes()
    assert len(recipes) == 10
    result = runner.run("ndvi", [46, 29, 48, 30], "2024-01-01", "2024-12-31")
    assert result["recipe"] == "ndvi"


def test_cog_manager():
    mgr = COGManager()
    cogs = mgr.list_cogs()
    assert cogs == []


def test_stac_catalog():
    cat = STACCatalog()
    col = cat.create_collection("test")
    assert col["id"] == "test"


def test_tile_bbox():
    bbox = tile_bbox(10, 512, 384)
    assert len(bbox) == 4
    assert bbox[0] < bbox[2]
    assert bbox[1] < bbox[3]


if __name__ == "__main__":
    test_bbox_utils()
    test_recipe_runner()
    test_cog_manager()
    test_stac_catalog()
    test_tile_bbox()
    print("All tests passed!")
