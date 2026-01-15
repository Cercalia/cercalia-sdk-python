#!/usr/bin/env python3
"""
Cercalia SDK - POI (Points of Interest) Examples

Examples based on the official API documentation:
1. Nearest POIs (straight-line distance)
2. Nearest POIs with routing
3. POIs along a route
4. POIs inside map extent
5. POIs with zoom filtering (gridsize)
6. POIs inside polygon (WKT)
7. Weather forecast
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    PoiService,
)
from cercalia.types.poi import (
    PoiNearestOptions,
    PoiNearestWithRoutingOptions,
    PoiAlongRouteOptions,
    PoiInExtentOptions,
    PoiInPolygonOptions,
    MapExtent,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run POI examples."""
    print("=== Cercalia SDK - POI Examples ===\n")

    poi = PoiService(CONFIG)

    try:
        # Example 1: Get nearest POIs (straight-line distance)
        print("1. NEAREST POIs - STRAIGHT-LINE DISTANCE")
        print("   Example from docs: Gas stations (C001) near Madrid (40.3691,-3.589)\n")

        nearest_pois = poi.search_nearest(
            Coordinate(lat=40.3691, lng=-3.589),
            PoiNearestOptions(categories=["C001"], limit=2, radius=10000),
        )

        print("   Raw SDK Response:")
        print(json.dumps([p.model_dump() for p in nearest_pois], indent=2, default=str))
        print(f"\n   Found {len(nearest_pois)} POIs")

        if nearest_pois:
            p = nearest_pois[0]
            print(f"   Closest: {p.name}")
            print(f"   Category: {p.category_code}, Subcategory: {p.subcategory_code}")
            if p.ge:
                print(f"   Locality: {p.ge.locality} (Code: {p.ge.locality_code})")
                print(f"   Municipality: {p.ge.municipality} (Code: {p.ge.municipality_code})")
            print(f"   Distance: {p.distance}m")
            print(f"   Coordinates: {p.coord.lat}, {p.coord.lng}\n")

        # Example 2: Get nearest POIs with routing
        print("2. NEAREST POIs - USING ROUTING")
        print("   Example from docs: Gas stations (C001) near Madrid, ordered by route time\n")

        routed_pois = poi.search_nearest_with_routing(
            Coordinate(lat=40.3691, lng=-3.589),
            PoiNearestWithRoutingOptions(categories=["C001"], limit=2, weight="time", inverse=0),
        )

        print("   Raw SDK Response:")
        print(json.dumps([p.model_dump() for p in routed_pois], indent=2, default=str))
        print(f"\n   Found {len(routed_pois)} POIs")

        if routed_pois:
            p = routed_pois[0]
            print(f"   Closest by route: {p.name}")
            print(f"   Straight distance: {p.distance}m")
            if p.route_distance:
                print(f"   Route distance: {p.route_distance}m")
            if p.route_time:
                print(f"   Route time: {p.route_time}ms ({round(p.route_time / 1000)}s)")
            if p.route_weight:
                print(f"   Route weight: {p.route_weight}\n")

        # Example 3: Get POIs along a route
        print("3. POIs ALONG A ROUTE")
        print("   Example from docs: POIs along a specific route (requires route ID)\n")
        print(
            "   Note: This example uses a sample route ID - replace with actual route ID from routing service"
        )

        try:
            along_route = poi.search_along_route(
                PoiAlongRouteOptions(
                    route_id="2767920,2778988|0.6167333,0.6414299",
                    route_weight="time",
                    categories=["C001"],
                    buffer=50,
                    tolerance=5,
                )
            )

            print("   Raw SDK Response:")
            print(json.dumps([p.model_dump() for p in along_route], indent=2, default=str))
            print(f"\n   Found {len(along_route)} POIs along route")

            if along_route:
                print(f"   First POI: {along_route[0].name}")
                if along_route[0].ge:
                    print(f"   Municipality: {along_route[0].ge.municipality}\n")
        except Exception as e:
            print(f"   Expected error (route ID may be expired): {e}\n")

        # Example 4: Get POIs inside map extent
        print("4. POIs INSIDE MAP EXTENT")
        print("   Example from docs: Gas stations in Huesca map extent\n")

        in_extent = poi.search_in_extent(
            MapExtent(
                upper_left=Coordinate(lat=42.144102962, lng=-0.414886914),
                lower_right=Coordinate(lat=42.139342832, lng=-0.407628526),
            ),
            PoiInExtentOptions(categories=["D00GAS"]),
        )

        print("   Raw SDK Response:")
        print(json.dumps([p.model_dump() for p in in_extent], indent=2, default=str))
        print(f"\n   Found {len(in_extent)} POIs in extent")

        if in_extent:
            p = in_extent[0]
            print(f"   First POI: {p.name}")
            print(f"   Category: {p.category_code}, Subcategory: {p.subcategory_code}")
            if p.info:
                print(f"   Info: {p.info}")
            if p.ge:
                print(f"   Subregion: {p.ge.subregion} (Code: {p.ge.subregion_code})\n")

        # Example 5: Get POIs with zoom filtering (gridsize)
        print("5. POIs WITH ZOOM FILTERING (GRIDSIZE)")
        print("   Example from docs: Gas stations in Huesca, filtered by grid\n")

        grid_filtered = poi.search_in_extent(
            MapExtent(
                upper_left=Coordinate(lat=42.144102962, lng=-0.414886914),
                lower_right=Coordinate(lat=42.139342832, lng=-0.407628526),
            ),
            PoiInExtentOptions(categories=["D00GAS"], grid_size=100),
        )

        print("   Raw SDK Response:")
        print(json.dumps([p.model_dump() for p in grid_filtered], indent=2, default=str))
        print(f"\n   Found {len(grid_filtered)} POIs (filtered by grid)")
        print("   Grid filtering reduces POI density for better map visualization\n")

        # Example 6: Get POIs inside a polygon
        print("6. POIs INSIDE POLYGON (WKT)")
        print("   Example from docs: Gas stations inside Barcelona polygon\n")

        # Simplified polygon around Barcelona center
        wkt = "POLYGON((2.16 41.42, 2.18 41.42, 2.18 41.39, 2.16 41.39, 2.16 41.42))"
        in_polygon = poi.search_in_polygon(PoiInPolygonOptions(wkt=wkt, categories=["C001"]))

        print("   Raw SDK Response:")
        print(json.dumps([p.model_dump() for p in in_polygon], indent=2, default=str))
        print(f"\n   Found {len(in_polygon)} POIs inside polygon")

        if in_polygon:
            p = in_polygon[0]
            print(f"   First POI: {p.name}")
            if p.ge:
                print(f"   Street: {p.ge.street} {p.ge.house_number or ''}")
                print(f"   Locality: {p.ge.locality}")
            print(f"   Coordinates: {p.coord.lat}, {p.coord.lng}\n")

        # Example 7: Weather forecast
        print("7. WEATHER FORECAST")
        print("   Example from docs: Weather for Barcelona (41.39818,2.1490287)\n")

        weather = poi.get_weather_forecast(Coordinate(lat=41.39818, lng=2.1490287))

        if weather and weather.forecasts:
            print("   Raw SDK Response:")
            print(json.dumps(weather.model_dump(), indent=2, default=str))
            print(f"\n   Weather station: {weather.location_name}")
            print(f"   Coordinates: {weather.coord.lat}, {weather.coord.lng}")
            print(f"   Last update: {weather.last_update}")
            print(f"   Forecast days available: {len(weather.forecasts)}")
            print("\n   First day forecast:")
            day1 = weather.forecasts[0]
            print(f"     Date: {day1.date}")
            print(f"     Temperature: {day1.temperature_min}C - {day1.temperature_max}C")
            print(f"     Sky conditions (00-12): {day1.sky_conditions_00_12}")
            print(f"     Sky conditions (12-24): {day1.sky_conditions_12_24}")
            print(
                f"\n   Note: The forecast contains {len(weather.forecasts)} days of weather data\n"
            )

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
