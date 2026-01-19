#!/usr/bin/env python3
"""
Cercalia SDK - Main Example

Complete workflow demonstrating multiple services working together:
1. Geocode a location
2. Calculate a route from that location to another point
"""

import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    GeocodingService,
    RoutingService,
)
from cercalia.types import GeocodingOptions

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run the main example."""
    print("--- Cercalia SDK Python Example ---")

    try:
        # Initialize services
        geocoding = GeocodingService(CONFIG)
        routing = RoutingService(CONFIG)

        # 1. Geocode a location
        print("\n1. Geocoding 'Sants Estació, Barcelona'...")
        candidates = geocoding.geocode(
            GeocodingOptions(
                street="Sants Estació",
                locality="Barcelona",
                country_code="ESP",
            )
        )

        if not candidates:
            print("No locations found.")
            return

        location = candidates[0]
        print(f"Found: {location.name} at ({location.coord.lng}, {location.coord.lat})")

        # 2. Calculate a route from that location to another
        print("\n2. Calculating route to 'Plaza Cataluña'...")
        origin = Coordinate(lat=location.coord.lat, lng=location.coord.lng)
        destination = Coordinate(lat=41.387015, lng=2.170047)  # Plaza Cataluña

        route_result = routing.calculate_route(origin, destination)

        print("Route found!")
        print(f"Distance: {route_result.distance / 1000:.2f} km")
        print(f"Duration: {route_result.duration // 60} minutes")

        if route_result.wkt:
            print("\nRoute Geometry (WKT):")
            print(f"{route_result.wkt[:50]}...")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
