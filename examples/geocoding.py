#!/usr/bin/env python3
"""
Cercalia SDK - Geocoding Examples

Examples based on the official API documentation:
1. Structured address search
2. Single parameter search
3. Locality search
4. Postal code search
5. Road milestone geocoding
6. Cities by postal code
7. Advanced search with administrative levels
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import CercaliaConfig, GeocodingService
from cercalia.types import GeocodingOptions

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run geocoding examples."""
    print("=== Cercalia SDK - Geocoding Examples ===\n")

    geocoding = GeocodingService(CONFIG)

    try:
        # Example 1: Structured Search (separate parameters)
        print("1. STRUCTURED ADDRESS SEARCH")
        print('   Example from docs: "diagonal 22, barcelona"\n')
        structured_results = geocoding.geocode(
            GeocodingOptions(
                street="diagonal 22",
                locality="barcelona",
                country_code="ESP",
            )
        )
        print("Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in structured_results], indent=2, default=str))
        print(f"\n   Found {len(structured_results)} results")
        if structured_results:
            r = structured_results[0]
            print(f"   Best match: {r.name}")
            print(f"   Locality: {r.locality} (ID: {r.locality_code})")
            print(f"   Municipality: {r.municipality} (ID: {r.municipality_code})")
            print(f"   Coordinates: {r.coord.lat}, {r.coord.lng}")
            print(f"   Type: {r.type}, Level: {r.level}\n")

        # Example 2: Single Parameter Search
        print("2. SINGLE PARAMETER SEARCH")
        print('   Example from docs: "provença 589, 08026 barcelona"\n')
        single_results = geocoding.geocode(
            GeocodingOptions(
                street="provença 589, 08026 barcelona",
                country_code="ESP",
            )
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in single_results], indent=2, default=str))
        print(f"\n   Found {len(single_results)} results")
        if single_results:
            r = single_results[0]
            print(f"   Address: {r.name}")
            print(f"   Postal Code: {r.postal_code}")
            print(f"   District: {r.district} (ID: {r.district_code})")
            print(f"   Subregion: {r.subregion} (ID: {r.subregion_code})")
            print(f"   Region: {r.region} (ID: {r.region_code})\n")

        # Example 3: Locality Only Search
        print("3. LOCALITY SEARCH")
        print("   Searching for: Madrid\n")
        locality_results = geocoding.geocode(
            GeocodingOptions(
                locality="Madrid",
                country_code="ESP",
            )
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in locality_results], indent=2, default=str))
        print(f"\n   Found {len(locality_results)} results")
        madrid_city = next((r for r in locality_results if r.region == "Comunidad de Madrid"), None)
        if madrid_city:
            print(f"   Madrid center: {madrid_city.coord.lat}, {madrid_city.coord.lng}")
            print(f"   Municipality ID: {madrid_city.municipality_code}")
            print(f"   Region ID: {madrid_city.region_code}\n")

        # Example 4: Postal Code Search
        print("4. POSTAL CODE SEARCH")
        print("   Searching for: 08025\n")
        postal_results = geocoding.geocode(
            GeocodingOptions(
                postal_code="08025",
                country_code="ESP",
            )
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in postal_results], indent=2, default=str))
        print(f"\n   Found {len(postal_results)} results")
        if postal_results:
            print(
                f"   Postal code center: {postal_results[0].coord.lat}, {postal_results[0].coord.lng}\n"
            )

        # Example 5: Road Milestone (Single Result)
        print("5. ROAD MILESTONE GEOCODING - SINGLE RESULT")
        print("   Example from docs: M-45, KM 12 (Madrid)\n")
        road_results = geocoding.geocode_road(
            road_name="M-45",
            km=12,
            options=GeocodingOptions(
                subregion="Madrid",
                country_code="ESP",
            ),
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in road_results], indent=2, default=str))
        print(f"\n   Found {len(road_results)} results")
        if road_results:
            r = road_results[0]
            print(f"   Location: {r.name}")
            print(f"   Type: {r.type}")
            print(f"   Geometry level: {r.level}")
            print(f"   Municipality: {r.municipality} (ID: {r.municipality_code})")
            print(f"   Coordinates: {r.coord.lat}, {r.coord.lng}\n")

        # Example 6: Ambiguous Road Milestone (Multiple Candidates)
        print("6. ROAD MILESTONE - AMBIGUOUS (MULTIPLE CANDIDATES)")
        print("   Example from docs: A-231, KM 13\n")
        ambig_results = geocoding.geocode_road(
            road_name="A-231",
            km=13,
            options=GeocodingOptions(
                country_code="ESP",
            ),
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in ambig_results], indent=2, default=str))
        print(f"\n   Found {len(ambig_results)} candidates:\n")
        for i, r in enumerate(ambig_results):
            print(f"   Candidate {i + 1}:")
            print(f"     Municipality: {r.municipality} ({r.municipality_code})")
            print(f"     Subregion: {r.subregion} ({r.subregion_code})")
            print(f"     Region: {r.region}")
            print(f"     Coordinates: {r.coord.lat}, {r.coord.lng}\n")

        # Example 7: Cities by Postal Code
        print("7. LIST CITIES BY POSTAL CODE")
        print("   Example from docs: Postal code 40160\n")
        cities = geocoding.geocode_cities_by_postal_code("40160", "ESP")
        print("   Raw SDK Response:")
        print(json.dumps([c.model_dump() for c in cities], indent=2, default=str))
        print(f"\n   Found {len(cities)} cities:\n")
        for city in cities:
            print(f"   - {city.name}")
            print(f"     Municipality: {city.municipality} ({city.municipality_code})")
            print(f"     Subregion: {city.subregion} ({city.subregion_code})")
            print(f"     Region: {city.region} ({city.region_code})")
            print(f"     Coordinates: {city.coord.lat}, {city.coord.lng}\n")

        # Example 8: Advanced Search with Region/Subregion
        print("8. ADVANCED SEARCH WITH ADMINISTRATIVE LEVELS")
        print("   Searching: Sabadell, Cataluña, Barcelona\n")
        adv_results = geocoding.geocode(
            GeocodingOptions(
                locality="Sabadell",
                region="Cataluña",
                subregion="Barcelona",
                country_code="ESP",
            )
        )
        print("   Raw SDK Response:")
        print(json.dumps([r.model_dump() for r in adv_results], indent=2, default=str))
        print(f"\n   Found {len(adv_results)} results")
        if adv_results:
            r = adv_results[0]
            print(f"   Location: {r.name}")
            print(f"   Municipality: {r.municipality} ({r.municipality_code})")
            print(f"   Subregion: {r.subregion} ({r.subregion_code})")
            print(f"   Region: {r.region} ({r.region_code})")
            print(f"   Country: {r.country} (ID: {r.country_code})\n")

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
