#!/usr/bin/env python3
"""
Cercalia SDK - Proximity Examples

Examples based on the official API documentation:
1. Get the nearest POIs
2. Get the nearest POIs with routing
3. Find by category
4. Multiple categories search
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    ProximityService,
    ProximityOptions,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run proximity examples."""
    print("=== Cercalia SDK - Proximity Service Examples ===\n")

    proximity = ProximityService(CONFIG)

    try:
        # Example 1: Get the N nearest POIs
        print("1. GET THE NEAREST POIs")
        print("   Finding nearest gas stations (C001) near Madrid center...\n")

        madrid_center = Coordinate(lat=40.3691, lng=-3.589)
        nearest_result = proximity.find_nearest(
            ProximityOptions(
                center=madrid_center,
                categories=["C001"],  # Gas stations
                count=2,
                max_radius=10000,  # 10km radius
            )
        )

        print(f"   Found {nearest_result.total_found} gas stations:")

        for index, item in enumerate(nearest_result.items):
            print(f"\n   {index + 1}. {item.name}")
            print(f"      ID: {item.id}")
            print(f"      Category: {item.category_code}")
            print(f"      Distance: {item.distance}m")
            if item.position is not None:
                print(f"      Position: {item.position}")
            print(f"      Coordinates: ({item.coord.lat}, {item.coord.lng})")
            if item.geometry:
                print(f"      Geometry Type: {item.geometry}")

            if item.ge:
                print("      Address:")
                if item.ge.street:
                    print(f"        Street: {item.ge.street}")
                if item.ge.locality:
                    print(f"        Locality: {item.ge.locality} ({item.ge.locality_code})")
                if item.ge.municipality:
                    print(
                        f"        Municipality: {item.ge.municipality} ({item.ge.municipality_code})"
                    )
                if item.ge.region:
                    print(f"        Region: {item.ge.region} ({item.ge.region_code})")
                if item.ge.country:
                    print(f"        Country: {item.ge.country} ({item.ge.country_code})")

            if item.info:
                print(f"      Info: {item.info[:100]}...")

        # Example 2: Get the N nearest POIs with routing
        print("\n\n2. GET THE NEAREST POIs WITH ROUTING")
        print("   Finding nearest gas stations with routing information (by time)...\n")

        routing_result = proximity.find_nearest_with_routing(
            madrid_center,
            "C001",  # Gas station
            "time",
            2,
        )

        print(f"   Found {routing_result.total_found} gas stations with routing:")

        for index, item in enumerate(routing_result.items):
            print(f"\n   {index + 1}. {item.name}")
            print(f"      Straight-line distance: {item.distance}m")
            if item.route_distance:
                print(f"      Route distance: {item.route_distance}m")
            if item.route_time:
                print(f"      Route time: {item.route_time / 1000:.0f}s")
            if item.route_realtime:
                print(f"      Route time (realtime): {item.route_realtime / 1000:.0f}s")
            if item.route_weight:
                print(f"      Route weight: {item.route_weight}")

        # Example 3: Find nearest by category (simplified)
        print("\n\n3. FIND NEAREST BY CATEGORY (SIMPLIFIED)")
        print("   Finding nearest restaurants (C014) in Barcelona...\n")

        barcelona_center = Coordinate(lat=41.3851, lng=2.1734)
        restaurants_result = proximity.find_nearest_by_category(
            barcelona_center,
            "C014",  # Restaurants
            5,
        )

        print(f"   Found {restaurants_result.total_found} restaurants:")

        for index, item in enumerate(restaurants_result.items):
            print(f"   {index + 1}. {item.name} - {item.distance}m away")

        # Example 4: Multiple categories search
        print("\n\n4. MULTIPLE CATEGORIES SEARCH")
        print("   Finding gas stations (C001) and pharmacies (C026) in Barcelona...\n")

        multi_category_result = proximity.find_nearest(
            ProximityOptions(center=barcelona_center, categories=["C001", "C026"], count=10)
        )

        print(f"   Found {multi_category_result.total_found} POIs:")

        # Count by category
        category_counts: dict[str, int] = {}
        for item in multi_category_result.items:
            cat = item.category_code or "unknown"
            category_counts[cat] = category_counts.get(cat, 0) + 1

        print("   Category breakdown:")
        for cat, count in category_counts.items():
            name = "Gas Stations" if cat == "C001" else "Pharmacies" if cat == "C026" else cat
            print(f"     {name}: {count}")

        print("\n   First 3 results:")
        for index, item in enumerate(multi_category_result.items[:3]):
            cat_name = (
                "Gas Station"
                if item.category_code == "C001"
                else "Pharmacy"
                if item.category_code == "C026"
                else item.category_code or "Unknown"
            )
            print(f"   {index + 1}. [{cat_name}] {item.name} - {item.distance}m")

        print("\n=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
