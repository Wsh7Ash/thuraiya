"""Map visualization utilities using matplotlib and Deck.gl compatible formats."""

from typing import List, Optional, Dict, Any
import json


def create_map(center=None, zoom=10):
    return {"type": "map", "center": center or [47.0, 29.0], "zoom": zoom, "layers": []}


def add_cog_layer(map_obj, cog_url, colormap="viridis", opacity=0.7):
    map_obj["layers"].append({"type": "cog", "url": cog_url, "colormap": colormap, "opacity": opacity})
    return map_obj


def add_recipe_overlay(map_obj, recipe_results):
    map_obj["layers"].append({"type": "recipe", "data": recipe_results})
    return map_obj


def save_map_html(map_obj, output_path):
    html = """<!DOCTYPE html>
<html><head><title>Thuraiya Map</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
</head><body>
<div id="map" style="width:100vw;height:100vh;"></div>
<script>
var map = L.map("map").setView(""" + json.dumps(map_obj["center"]) + ", " + str(map_obj.get("zoom", 10)) + """);
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png").addTo(map);
</script></body></html>"""
    with open(output_path, "w") as f:
        f.write(html)
    return output_path
