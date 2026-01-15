#!/usr/bin/env python3
"""
Cercalia SDK - Geoment (Geographic Element Geometry) Examples

Examples based on the official API documentation:
1. Municipality geometry download
2. Foreign municipality geometry
3. Region geometry download
4. Postal code geometry download
5. Simplified geometry (with tolerance)
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    GeomentService,
    GeomentMunicipalityOptions,
    GeomentPostalCodeOptions,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run geoment examples."""
    print("=== Cercalia SDK - Geoment (Geographic Element Geometry) Examples ===\n")

    geoment = GeomentService(CONFIG)

    try:
        # Example 1: Municipality Geometry (Madrid)
        print("1. MUNICIPALITY GEOMETRY DOWNLOAD")
        print("   Example from docs: Madrid municipality (ESP280796)\n")

        madrid_geom = geoment.get_municipality_geometry(
            GeomentMunicipalityOptions(munc="ESP280796", tolerance=0)
        )

        print("   Raw SDK Response:")
        print(json.dumps(madrid_geom.model_dump(), indent=2, default=str))
        print(f"\n   Code: {madrid_geom.code}")
        print(f"   Name: {madrid_geom.name}")
        print(f"   Type: {madrid_geom.type}")
        print(f"   Geometry Level: {madrid_geom.level}")
        print(f"   WKT length: {len(madrid_geom.wkt)} characters\n")

        # Example 2: Foreign Municipality (London Westminster)
        print("2. FOREIGN MUNICIPALITY GEOMETRY")
        print("   Example from docs: London Westminster (GBRE02AP)\n")

        london_geom = geoment.get_municipality_geometry(
            GeomentMunicipalityOptions(munc="GBRE02AP", tolerance=0)
        )

        print("   Raw SDK Response:")
        print(json.dumps(london_geom.model_dump(), indent=2, default=str))
        print(f"\n   Code: {london_geom.code}")
        print(f"   Name: {london_geom.name}")
        print(f"   WKT preview: {london_geom.wkt[:100]}...\n")

        # Example 3: Region Geometry (Madrid Region)
        print("3. REGION GEOMETRY DOWNLOAD")
        print("   Example from docs: Madrid region (ESP28)\n")

        region_geom = geoment.get_municipality_geometry(
            GeomentMunicipalityOptions(subregc="ESP28", tolerance=0)
        )

        print("   Raw SDK Response:")
        print(json.dumps(region_geom.model_dump(), indent=2, default=str))
        print(f"\n   Code: {region_geom.code}")
        print(f"   Name: {region_geom.name}")
        print(f"   Type: {region_geom.type}")
        print(f"   WKT length: {len(region_geom.wkt)} characters\n")

        # Example 4: Postal Code Geometry (USA)
        print("4. POSTAL CODE GEOMETRY DOWNLOAD")
        print("   Example from docs: Postal code 06405 (USA)\n")

        postal_code_geom = geoment.get_postal_code_geometry(
            GeomentPostalCodeOptions(pcode="06405", ctryc="USA", tolerance=0)
        )

        print("   Raw SDK Response:")
        print(json.dumps(postal_code_geom.model_dump(), indent=2, default=str))
        print(f"\n   Code: {postal_code_geom.code}")
        print(f"   Name: {postal_code_geom.name}")
        print(f"   Type: {postal_code_geom.type}")
        print(f"   Geometry Level: {postal_code_geom.level}")
        print(f"   WKT preview: {postal_code_geom.wkt[:100]}...\n")

        # Example 5: Simplified Geometry (higher tolerance)
        print("5. SIMPLIFIED GEOMETRY (with tolerance)")
        print("   Comparing original vs. simplified municipality geometry\n")

        zaragoza_original = geoment.get_municipality_geometry(
            GeomentMunicipalityOptions(munc="ESP502973", tolerance=0)
        )

        zaragoza_simplified = geoment.get_municipality_geometry(
            GeomentMunicipalityOptions(munc="ESP502973", tolerance=100)  # 100 meters simplification
        )

        print("   Original geometry:")
        print(f"     WKT length: {len(zaragoza_original.wkt)} characters")
        print("   Simplified geometry (100m tolerance):")
        print(f"     WKT length: {len(zaragoza_simplified.wkt)} characters")
        reduction = (1 - len(zaragoza_simplified.wkt) / len(zaragoza_original.wkt)) * 100
        print(f"     Reduction: {reduction:.1f}%\n")

        print("=== All examples completed successfully ===")
        print("\nNote: WKT (Well-Known Text) geometries can be used with spatial libraries")
        print("like Shapely, GeoPandas, PostGIS, or displayed on maps with Folium/Leaflet.")
        print("\nSupported geographic elements:")
        print("  - Municipalities (munc parameter)")
        print("  - Regions/Subregions (subregc parameter)")
        print("  - Postal Codes (pcode + ctryc parameters)")
        print("  - POIs (poic parameter - if available)")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
