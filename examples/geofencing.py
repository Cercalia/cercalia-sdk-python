#!/usr/bin/env python3
"""
Cercalia SDK - Geofencing Examples

Demonstrates point-in-polygon geofencing using the Cercalia InsideGeoms API.
Use cases: delivery zone validation, fleet monitoring, service area verification.

Examples:
1. Check points inside a circular zone
2. Check points inside a polygon zone
3. Multiple zones and points
4. Check single point
5. Is point inside circle (convenience method)
6. Filter points to only those inside zone
7. Rectangle geofence
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    GeofencingService,
    GeofenceShape,
    GeofencePoint,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run geofencing examples."""
    print("=== Cercalia SDK - Geofencing Examples ===\n")

    service = GeofencingService(CONFIG)

    try:
        # Example 1: Check points inside a circular zone
        print("1. CHECK POINTS INSIDE CIRCULAR ZONE")
        print("   Use Case: Delivery zone validation\n")

        warehouse_location = Coordinate(lat=41.3874, lng=2.1686)  # Plaça Catalunya
        zone = service.create_circle("warehouse-zone", warehouse_location, 1000)  # 1km radius

        delivery_points = [
            GeofencePoint(id="delivery-1", coord=Coordinate(lat=41.3850, lng=2.1700)),  # Inside
            GeofencePoint(id="delivery-2", coord=Coordinate(lat=41.3900, lng=2.1650)),  # Inside
            GeofencePoint(
                id="delivery-3", coord=Coordinate(lat=41.4036, lng=2.1744)
            ),  # Outside (Sagrada Família)
        ]

        result1 = service.check([zone], delivery_points)
        print("   Raw SDK Response:")
        print(json.dumps(result1.model_dump(), indent=2, default=str))

        # Example 2: Check points inside a polygon zone
        print("\n\n2. CHECK POINTS INSIDE POLYGON ZONE")
        print("   Use Case: Service area verification\n")

        service_area = GeofenceShape(
            id="eixample-zone",
            wkt="POLYGON((2.15 41.38, 2.18 41.38, 2.18 41.41, 2.15 41.41, 2.15 41.38))",
        )

        customers = [
            GeofencePoint(
                id="customer-1", coord=Coordinate(lat=41.4036, lng=2.1744)
            ),  # Sagrada Família - Inside
            GeofencePoint(
                id="customer-2", coord=Coordinate(lat=41.3809, lng=2.1228)
            ),  # Camp Nou - Outside
            GeofencePoint(id="customer-3", coord=Coordinate(lat=41.3900, lng=2.1650)),  # Inside
        ]

        result2 = service.check([service_area], customers)
        print("   Raw SDK Response:")
        print(json.dumps(result2.model_dump(), indent=2, default=str))

        # Example 3: Multiple zones and points
        print("\n\n3. MULTIPLE ZONES AND POINTS")
        print("   Use Case: Fleet monitoring - which vehicles are in which zones\n")

        zones = [
            service.create_circle(
                "zone-center", Coordinate(lat=41.3874, lng=2.1686), 500
            ),  # Downtown
            service.create_circle(
                "zone-north", Coordinate(lat=41.4036, lng=2.1744), 300
            ),  # Sagrada Família
            GeofenceShape(
                id="zone-polygon",
                wkt="POLYGON((2.15 41.38, 2.18 41.38, 2.18 41.41, 2.15 41.41, 2.15 41.38))",
            ),
        ]

        vehicles = [
            GeofencePoint(id="vehicle-1", coord=Coordinate(lat=41.3874, lng=2.1686)),  # Center
            GeofencePoint(
                id="vehicle-2", coord=Coordinate(lat=41.4036, lng=2.1744)
            ),  # Sagrada Família
            GeofencePoint(
                id="vehicle-3", coord=Coordinate(lat=41.3809, lng=2.1228)
            ),  # Camp Nou (outside all)
            GeofencePoint(
                id="vehicle-4", coord=Coordinate(lat=41.3900, lng=2.1650)
            ),  # Inside polygon
        ]

        result3 = service.check(zones, vehicles)
        print("   Raw SDK Response:")
        print(json.dumps(result3.model_dump(), indent=2, default=str))

        # Example 4: Check single point
        print("\n\n4. CHECK IF SINGLE POINT IS INSIDE ANY ZONE")
        print("   Use Case: Quick zone lookup\n")

        check_point = Coordinate(lat=41.3874, lng=2.1686)  # Plaça Catalunya
        all_zones = [
            service.create_circle("downtown", Coordinate(lat=41.3874, lng=2.1686), 1000),
            service.create_circle("sagrada-familia", Coordinate(lat=41.4036, lng=2.1744), 500),
            GeofenceShape(
                id="eixample-polygon",
                wkt="POLYGON((2.15 41.38, 2.18 41.38, 2.18 41.41, 2.15 41.41, 2.15 41.38))",
            ),
        ]

        matching_zones = service.check_point(all_zones, check_point)
        print(f"   Point: ({check_point.lat}, {check_point.lng})")
        print(f"   Matching zones: {matching_zones}")

        # Example 5: Is inside circle (convenience method)
        print("\n\n5. IS POINT INSIDE CIRCLE (CONVENIENCE)")
        print("   Use Case: Proximity check\n")

        warehouse = Coordinate(lat=41.3874, lng=2.1686)
        delivery = Coordinate(lat=41.3880, lng=2.1690)

        is_near_warehouse = service.is_inside_circle(
            warehouse,
            500,  # 500m radius
            delivery,
        )

        print(f"   Warehouse: ({warehouse.lat}, {warehouse.lng})")
        print(f"   Delivery: ({delivery.lat}, {delivery.lng})")
        print(f"   Is within 500m radius: {is_near_warehouse}")

        # Example 6: Filter points in shape
        print("\n\n6. FILTER POINTS TO ONLY THOSE INSIDE ZONE")
        print("   Use Case: Customer filtering for delivery eligibility\n")

        delivery_zone = service.create_circle(
            "delivery-zone",
            Coordinate(lat=41.3874, lng=2.1686),
            2000,  # 2km radius
        )

        all_customers = [
            GeofencePoint(
                id="customer-1", coord=Coordinate(lat=41.3874, lng=2.1686)
            ),  # Downtown - Inside
            GeofencePoint(
                id="customer-2", coord=Coordinate(lat=41.3880, lng=2.1690)
            ),  # Nearby - Inside
            GeofencePoint(
                id="customer-3", coord=Coordinate(lat=41.4036, lng=2.1744)
            ),  # Sagrada Família - Inside
            GeofencePoint(
                id="customer-4", coord=Coordinate(lat=42.0, lng=3.0)
            ),  # Far away - Outside
            GeofencePoint(
                id="customer-5", coord=Coordinate(lat=41.3809, lng=2.1228)
            ),  # Camp Nou - Outside
        ]

        eligible_customers = service.filter_points_in_shape(delivery_zone, all_customers)

        print(f"   Total customers: {len(all_customers)}")
        print(f"   Eligible customers: {len(eligible_customers)}")
        print("   Eligible customer IDs:")
        for customer in eligible_customers:
            print(f"     - {customer.id}")

        # Example 7: Create and check rectangle geofence
        print("\n\n7. RECTANGLE GEOFENCE")
        print("   Use Case: Rectangular service area\n")

        rect = service.create_rectangle(
            "service-area",
            Coordinate(lat=41.37, lng=2.15),  # Southwest corner
            Coordinate(lat=41.40, lng=2.19),  # Northeast corner
        )

        test_points = [
            GeofencePoint(
                id="point-1", coord=Coordinate(lat=41.3874, lng=2.1686)
            ),  # Inside (Plaça Catalunya)
            GeofencePoint(
                id="point-2", coord=Coordinate(lat=41.4036, lng=2.1744)
            ),  # Outside (too north)
            GeofencePoint(id="point-3", coord=Coordinate(lat=41.3800, lng=2.1700)),  # Inside
        ]

        result7 = service.check([rect], test_points)
        print(f"   Rectangle WKT: {rect.wkt}")
        print("   Raw SDK Response:")
        print(json.dumps(result7.model_dump(), indent=2, default=str))

        print("\n=== All Examples Completed Successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
