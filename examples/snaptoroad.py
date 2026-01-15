#!/usr/bin/env python3
"""
Cercalia SDK - Snap to Road Examples

Demonstrates GPS track map matching using the Cercalia GeomTrack API.
Based on the official documentation example.

Use cases: Fleet vehicle tracking, trip reconstruction, speed violation analysis.
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    SnapToRoadService,
    SnapToRoadPoint,
    SnapToRoadOptions,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run snap to road examples."""
    print("=== Cercalia SDK - Snap to Road Example ===\n")
    print("Based on official documentation example:")
    print("https://docs.cercalia.com/docs/cercalia-webservices/snap-to-road/\n")

    snap_to_road = SnapToRoadService(CONFIG)

    try:
        # OFFICIAL DOCUMENTATION EXAMPLE
        # Request URL from docs:
        # https://lb.cercalia.com/services/v2/json?cmd=geomtrack&mode=regular&
        # TRACK=[2.825850,41.969279@0,45@@70@@@A],[2.822355,41.965995@0,45@@10@@@A],[2.828963,41.968589@0,45@@10@@@B],[2.828278,41.965013@0,45@@10@@@B]&
        # SPEEDING=true&SPEEDTOLERANCE=10&SRS=EPSG:4326&key=YOUR_API_KEY

        print("Track Format: [lng,lat@compass,angle@@speed@@@attribute]")
        print("Example: [2.825850,41.969279@0,45@@70@@@A]\n")

        # Exact GPS track from documentation
        track = [
            SnapToRoadPoint(
                coord=Coordinate(lng=2.825850, lat=41.969279),
                compass=0,
                angle=45,
                speed=70,
                attribute="A",
            ),
            SnapToRoadPoint(
                coord=Coordinate(lng=2.822355, lat=41.965995),
                compass=0,
                angle=45,
                speed=10,
                attribute="A",
            ),
            SnapToRoadPoint(
                coord=Coordinate(lng=2.828963, lat=41.968589),
                compass=0,
                angle=45,
                speed=10,
                attribute="B",
            ),
            SnapToRoadPoint(
                coord=Coordinate(lng=2.828278, lat=41.965013),
                compass=0,
                angle=45,
                speed=10,
                attribute="B",
            ),
        ]

        # Options from documentation
        options = SnapToRoadOptions(speeding=True, speed_tolerance=10)

        print("Parameters:")
        print("  - 4 GPS points with speed and direction data")
        print("  - speeding: true (detect speed violations)")
        print("  - speedTolerance: 10 km/h")
        print("  - Segments grouped by attribute (A, B)\n")

        print("Making request to Cercalia API...\n")
        result = snap_to_road.match(track, options)

        print("Raw SDK Response:")
        print(json.dumps(result.model_dump(), indent=2, default=str))

        print("\nResult Summary:")
        print(f"  Total Distance: {result.total_distance:.2f} km")
        print(f"  Total Segments: {len(result.segments)}\n")

        print("Segments Detail:")
        for idx, seg in enumerate(result.segments):
            print(f"  Segment {idx + 1}:")
            print(f"    Attribute: {seg.attribute or 'N/A'}")
            print(f"    Distance: {seg.distance:.2f} km")
            print(f"    Speeding: {seg.speeding}")
            if seg.speeding_level is not None:
                print(f"    Speeding Level: {seg.speeding_level}")
            print(f"    WKT (first 80 chars): {seg.wkt[:80]}...")
            print()

        # Additional example: Simplified track matching
        print("\n--- Additional Example: Simplified Track Matching ---\n")

        simple_track = [
            SnapToRoadPoint(coord=Coordinate(lng=2.825850, lat=41.969279)),
            SnapToRoadPoint(coord=Coordinate(lng=2.822355, lat=41.965995)),
            SnapToRoadPoint(coord=Coordinate(lng=2.828963, lat=41.968589)),
            SnapToRoadPoint(coord=Coordinate(lng=2.828278, lat=41.965013)),
        ]

        simplified_result = snap_to_road.match_simplified(simple_track, tolerance=50)

        print("Simplified Result:")
        print(f"  Total Distance: {simplified_result.total_distance:.2f} km")
        print(f"  Segments: {len(simplified_result.segments)}")
        if simplified_result.segments:
            print(f"  First segment WKT length: {len(simplified_result.segments[0].wkt)} chars")

        print("\n=== Example completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
