#!/usr/bin/env python3
"""
Cercalia SDK - Routing Examples

Examples based on the official API documentation:
1. Simple car route
2. Route with waypoints
3. Route avoiding tolls
4. Real-time traffic route
5. Truck routing with restrictions
6. Distance and time only (no geometry)
7. Shortest distance route
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import CercaliaConfig, RoutingService, Coordinate

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run routing examples."""
    print("=== Cercalia SDK - Routing Examples ===\n")

    routing = RoutingService(CONFIG)

    # Define coordinates
    barcelona = Coordinate(lat=41.3851, lng=2.1734)
    madrid = Coordinate(lat=40.4168, lng=-3.7038)
    zaragoza = Coordinate(lat=41.6488, lng=-0.8891)
    valencia = Coordinate(lat=39.4699, lng=-0.3763)

    try:
        # Example 1: Simple car route
        print("1. SIMPLE CAR ROUTE (Barcelona -> Madrid)")
        print("   Example from docs: Basic route with time optimization\n")
        simple_route = routing.calculate_route(barcelona, madrid)
        print("Raw SDK Response:")
        print(json.dumps(simple_route.model_dump(), indent=2, default=str))
        print(f"\n   Distance: {simple_route.distance / 1000:.2f} km")
        print(f"   Duration: {simple_route.duration // 60} minutes")
        print(f"   WKT preview: {simple_route.wkt[:100]}...\n")

        # Example 2: Route with waypoints
        print("2. ROUTE WITH WAYPOINTS (Barcelona -> Zaragoza -> Valencia -> Madrid)")
        print("   Example from docs: Using mo_1, mo_2 parameters for intermediate stops\n")
        waypoint_route = routing.calculate_route(
            barcelona,
            madrid,
            waypoints=[zaragoza, valencia],
        )
        print("Raw SDK Response:")
        print(json.dumps(waypoint_route.model_dump(), indent=2, default=str))
        print(f"\n   Route: Barcelona -> Zaragoza -> Valencia -> Madrid")
        print(f"   Waypoints: {len(waypoint_route.waypoints) if waypoint_route.waypoints else 0}")
        print(f"   Total distance: {waypoint_route.distance / 1000:.2f} km")
        print(f"   Total duration: {waypoint_route.duration // 60} minutes\n")

        # Example 3: Route avoiding tolls
        print("3. ROUTE AVOIDING TOLLS (Barcelona -> Madrid)")
        print("   Example from docs: Comparing weight=time vs weight=money\n")
        with_tolls = routing.calculate_route(barcelona, madrid, avoid_tolls=False)
        without_tolls = routing.calculate_route(barcelona, madrid, avoid_tolls=True)

        diff_km = (without_tolls.distance - with_tolls.distance) / 1000
        diff_min = (without_tolls.duration - with_tolls.duration) / 60
        print(f"   With tolls (weight=time):")
        print(f"     Distance: {with_tolls.distance / 1000:.2f} km")
        print(f"     Duration: {with_tolls.duration // 60} minutes")
        print(f"   Without tolls (weight=money):")
        print(f"     Distance: {without_tolls.distance / 1000:.2f} km")
        print(f"     Duration: {without_tolls.duration // 60} minutes")
        print(f"   Difference: +{diff_km:.2f} km, +{int(diff_min)} minutes\n")

        # Example 4: Real-time traffic route
        print("4. ROUTE WITH REAL-TIME TRAFFIC")
        print("   Example from docs: Using weight=realtime and iweight=realtime\n")
        realtime_route = routing.calculate_route(barcelona, madrid, weight="realtime")
        print("Raw SDK Response:")
        print(json.dumps(realtime_route.model_dump(), indent=2, default=str))
        print(f"\n   Distance: {realtime_route.distance / 1000:.2f} km")
        print(f"   Duration (with traffic): {realtime_route.duration // 60} minutes")
        print("   Note: This route considers current traffic conditions\n")

        # Example 5: Truck routing with restrictions
        print("5. TRUCK ROUTING WITH PHYSICAL RESTRICTIONS")
        print("   Example from docs: Logistics network with truck parameters\n")
        truck_route = routing.calculate_route(
            barcelona,
            madrid,
            vehicle_type="truck",
            truck_weight=40000,  # 40 tons (in kg)
            truck_height=450,  # 4.5 meters (in cm)
            truck_width=255,  # 2.55 meters (in cm)
            truck_length=1800,  # 18 meters (in cm)
        )
        print("Raw SDK Response:")
        print(json.dumps(truck_route.model_dump(), indent=2, default=str))
        print(f"\n   Vehicle: 40t truck (H:4.5m, W:2.55m, L:18m)")
        print(f"   Network: logistics (net=logistics)")
        print(f"   Distance: {truck_route.distance / 1000:.2f} km")
        print(f"   Duration: {truck_route.duration // 60} minutes")
        print("   Note: Route considers truck restrictions (bridges, tunnels, weight limits)\n")

        # Example 6: Distance and time only (no geometry)
        print("6. GET DISTANCE AND TIME ONLY (No Geometry)")
        print("   Example from docs: Fast query with stagegeometry=0\n")
        distance_time = routing.get_distance_time(barcelona, madrid)
        print("Raw SDK Response:")
        print(json.dumps(distance_time.model_dump(), indent=2, default=str))
        print(f"\n   Distance: {distance_time.distance / 1000:.2f} km")
        print(f"   Duration: {distance_time.duration // 60} minutes")
        print("   Note: No WKT geometry returned (faster response)\n")

        # Example 7: Shortest distance route
        print("7. SHORTEST DISTANCE ROUTE (weight=distance)")
        print("   Example from docs: Optimize for shortest distance instead of time\n")
        shortest_route = routing.calculate_route(barcelona, madrid, weight="distance")
        print("Raw SDK Response:")
        print(json.dumps(shortest_route.model_dump(), indent=2, default=str))
        print(f"\n   Distance: {shortest_route.distance / 1000:.2f} km")
        print(f"   Duration: {shortest_route.duration // 60} minutes")
        print("   Note: Optimized for minimum distance (may take longer)\n")

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
