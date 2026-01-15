#!/usr/bin/env python3
"""
Cercalia SDK - Isochrone Examples

Examples based on the official API documentation:
1. Time-based isochrone
2. Distance-based isochrone
3. Multiple isochrones (concentric)
4. Simplified isochrone (convexhull)
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    IsochroneService,
)
from cercalia.types.isochrone import IsochroneOptions, IsochroneMultipleOptions

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run isochrone examples."""
    print("=== Cercalia SDK - Isochrone Examples ===\n")

    isochrone = IsochroneService(CONFIG)
    center = Coordinate(lat=41.9723144, lng=2.8260807)

    try:
        # Example 1: Time-based Isochrone
        print("1. TIME-BASED ISOCHRONE")
        print("   Example from docs: 2 minutes from Barcelona center\n")

        time_result = isochrone.calculate(
            center, IsochroneOptions(value=2, weight="time", method="concavehull")
        )

        print("   Raw SDK Response:")
        print(json.dumps(time_result.model_dump(), indent=2, default=str))
        print(f"\n   WKT polygon length: {len(time_result.wkt)} characters")
        print(f"   Center: {time_result.center.lat}, {time_result.center.lng}")
        print(f"   Value: {time_result.value} minutes")
        print(f"   Weight: {time_result.weight}")
        print(f"   Level (API raw value): {time_result.level} ms\n")

        # Example 2: Distance-based Isochrone
        print("2. DISTANCE-BASED ISOCHRONE")
        print("   1000 meters radius from center point\n")

        dist_result = isochrone.calculate(
            center, IsochroneOptions(value=1000, weight="distance", method="concavehull")
        )

        print("   Raw SDK Response:")
        print(json.dumps(dist_result.model_dump(), indent=2, default=str))
        print(f"\n   WKT polygon length: {len(dist_result.wkt)} characters")
        print(f"   Value: {dist_result.value} meters")
        print(f"   Weight: {dist_result.weight}")
        print(f"   Level (API raw value): {dist_result.level} m\n")

        # Example 3: Multiple Isochrones (concentric)
        print("3. MULTIPLE ISOCHRONES (CONCENTRIC)")
        print("   Example from docs: 2, 5, and 10 minute isochrones\n")

        multi_results = isochrone.calculate_multiple(
            center, [2, 5, 10], IsochroneMultipleOptions(weight="time", method="concavehull")
        )

        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in multi_results], indent=2, default=str))
        print(f"\n   Calculated {len(multi_results)} isochrone levels:\n")

        for i, result in enumerate(multi_results):
            print(f"   Level {i + 1}:")
            print(f"     Value: {result.value} minutes")
            print(f"     API Level: {result.level} ms")
            print(f"     WKT length: {len(result.wkt)} characters\n")

        # Example 4: Simplified Isochrone (convexhull)
        print("4. SIMPLIFIED ISOCHRONE (CONVEXHULL METHOD)")
        print("   Faster calculation with simpler polygon shape\n")

        convex_result = isochrone.calculate(
            center, IsochroneOptions(value=10, weight="time", method="convexhull")
        )

        print("   Raw SDK Response:")
        print(json.dumps(convex_result.model_dump(), indent=2, default=str))
        print(f"\n   Method: convexhull (simplified shape)")
        print(f"   WKT polygon length: {len(convex_result.wkt)} characters")
        print("   Compare with concavehull for accuracy vs performance trade-off\n")

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
