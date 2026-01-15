#!/usr/bin/env python3
"""
Cercalia SDK - Static Maps Examples

Examples based on the official API documentation:
1. City map
2. Map with markers
3. Circle shape
4. Rectangle shape
5. Polyline
6. Map with label
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    StaticMapsService,
    StaticMapMarker,
    RGBAColor,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run static maps examples."""
    print("=== Cercalia SDK - Static Maps Examples ===\n")

    static_maps = StaticMapsService(CONFIG)

    try:
        # Example 1: City Map
        print("1. CITY MAP")
        print("   Generate a static map centered on a city\n")

        city_map = static_maps.generate_city_map("Girona", "ESP", width=350, height=250)

        print("   Raw SDK Response:")
        print(json.dumps(city_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {city_map.image_url}")
        print(f"   Dimensions: {city_map.width}x{city_map.height}\n")

        # Example 2: Map with Markers
        print("2. MAP WITH MARKERS")
        print("   Place multiple markers on the map\n")

        markers_map = static_maps.generate_map_with_markers(
            [
                StaticMapMarker(coord=Coordinate(lat=41.3851, lng=2.1734), icon=1),
                StaticMapMarker(coord=Coordinate(lat=41.4034, lng=2.1741), icon=2),
            ],
            width=400,
            height=300,
        )

        print("   Raw SDK Response:")
        print(json.dumps(markers_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {markers_map.image_url}")
        print("   Number of markers: 2\n")

        # Example 3: Circle Shape
        print("3. CIRCLE SHAPE")
        print("   Draw a circle with custom colors\n")

        circle_map = static_maps.generate_map_with_circle(
            Coordinate(lat=41.439132726, lng=2.003108336),
            2000,
            outline_color=RGBAColor(r=255, g=0, b=0, a=128),
            outline_size=2,
            fill_color=RGBAColor(r=0, g=255, b=0, a=128),
            width=400,
            height=300,
        )

        print("   Raw SDK Response:")
        print(json.dumps(circle_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {circle_map.image_url}")
        print("   Circle radius: 2000 meters\n")

        # Example 4: Rectangle Shape
        print("4. RECTANGLE SHAPE")
        print("   Draw a rectangle defined by two corners\n")

        rectangle_map = static_maps.generate_map_with_rectangle(
            Coordinate(lat=41.98, lng=2.82),
            Coordinate(lat=41.96, lng=2.84),
            outline_color=RGBAColor(r=255, g=0, b=0),
            outline_size=3,
            fill_color=RGBAColor(r=0, g=255, b=0, a=128),
            width=400,
            height=300,
            city_name="Girona",
        )

        print("   Raw SDK Response:")
        print(json.dumps(rectangle_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {rectangle_map.image_url}")
        print("   Rectangle corners: (41.98, 2.82) to (41.96, 2.84)\n")

        # Example 5: Polyline
        print("5. POLYLINE")
        print("   Draw a multi-segment line connecting points\n")

        polyline_map = static_maps.generate_map_with_polyline(
            [
                Coordinate(lat=41.401902461, lng=2.142455003),
                Coordinate(lat=41.404628181, lng=2.155965665),
                Coordinate(lat=41.433339308, lng=2.179860852),
            ],
            outline_color=RGBAColor(r=255, g=0, b=0),
            outline_size=2,
            width=400,
            height=300,
        )

        print("   Raw SDK Response:")
        print(json.dumps(polyline_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {polyline_map.image_url}")
        print("   Number of line segments: 3\n")

        # Example 6: Map with Label
        print("6. MAP WITH LABEL")
        print("   Add a text label to the map\n")

        label_map = static_maps.generate_map_with_label(
            Coordinate(lat=41.3851, lng=2.1734),
            "Barcelona",
            outline_color=RGBAColor(r=0, g=0, b=0),
            outline_size=1,
            fill_color=RGBAColor(r=255, g=255, b=255),
            width=400,
            height=300,
        )

        print("   Raw SDK Response:")
        print(json.dumps(label_map.model_dump(), indent=2, default=str))
        print(f"\n   Image URL: {label_map.image_url}")
        print('   Label text: "Barcelona"\n')

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
