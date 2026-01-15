#!/usr/bin/env python3
"""
Cercalia SDK - Reverse Geocoding Examples

Examples based on the official API documentation:
1. Basic reverse geocoding (address)
2. Batch reverse geocoding
3. Get timezone information
4. Get intersecting regions (WKT polygon)
5. Get census section (Spain only)
6. Get SIGPAC parcel (Spain only)
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    ReverseGeocodingService,
)
from cercalia.types.reversegeocoding import (
    ReverseGeocodeOptions,
    TimezoneOptions,
)

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run reverse geocoding examples."""
    print("=== Cercalia SDK - Reverse Geocoding Examples ===\n")

    reverse = ReverseGeocodingService(CONFIG)

    try:
        # Example 1: Basic Reverse Geocoding (Address)
        print("1. REVERSE GEOCODING - ADDRESS")
        print("   Reverse geocoding coordinates to get address information...\n")

        jaen_coord = Coordinate(lat=37.777041, lng=-3.785477)
        address_result = reverse.reverse_geocode(jaen_coord, ReverseGeocodeOptions(level="adr"))

        if address_result:
            print("   Raw SDK Response:")
            print(json.dumps(address_result.model_dump(), indent=2, default=str))
            print(f"\n   Found address:")
            print(f"   Name: {address_result.ge.name}")
            print(f"   ID: {address_result.ge.id}")
            if address_result.ge.street:
                print(f"   Street: {address_result.ge.street} ({address_result.ge.street_code})")
            if address_result.ge.house_number:
                print(f"   House Number: {address_result.ge.house_number}")
            if address_result.ge.locality:
                print(
                    f"   Locality: {address_result.ge.locality} ({address_result.ge.locality_code})"
                )
            if address_result.ge.municipality:
                print(
                    f"   Municipality: {address_result.ge.municipality} ({address_result.ge.municipality_code})"
                )
            if address_result.ge.subregion:
                print(
                    f"   Subregion: {address_result.ge.subregion} ({address_result.ge.subregion_code})"
                )
            if address_result.ge.region:
                print(f"   Region: {address_result.ge.region} ({address_result.ge.region_code})")
            if address_result.ge.country:
                print(f"   Country: {address_result.ge.country} ({address_result.ge.country_code})")
            if address_result.ge.postal_code:
                print(f"   Postal Code: {address_result.ge.postal_code}")
            if address_result.distance is not None:
                print(f"   Distance from input: {address_result.distance}m")
            if address_result.max_speed:
                print(f"   Max Speed: {address_result.max_speed} km/h")
            print(f"   Type: {address_result.ge.type}")
            print(f"   Level: {address_result.ge.level}")
            print(
                f"   Coordinates: ({address_result.ge.coord.lat}, {address_result.ge.coord.lng})\n"
            )

        # Example 2: Batch Reverse Geocoding
        print("2. BATCH REVERSE GEOCODING")
        print("   Reverse geocoding multiple coordinates in one request...\n")

        coords = [
            Coordinate(lat=37.777041, lng=-3.785477),
            Coordinate(lat=37.877041, lng=-3.785770),
        ]

        batch_results = reverse.reverse_geocode_batch(coords, ReverseGeocodeOptions(level="adr"))

        print(f"   Found {len(batch_results)} results:")
        for index, result in enumerate(batch_results):
            print(f"\n   {index + 1}. {result.ge.name}")
            print(f"      Locality: {result.ge.locality or 'N/A'}")
            print(
                f"      Municipality: {result.ge.municipality or 'N/A'} ({result.ge.municipality_code or 'N/A'})"
            )
            if result.distance is not None:
                print(f"      Distance: {result.distance}m")

        # Example 3: Get Timezone Information
        print("\n\n3. GET TIMEZONE INFORMATION")
        print("   Getting timezone info for coordinates in Poland...\n")

        warsaw_coord = Coordinate(lat=52.252025, lng=20.995254)
        timezone_result = reverse.get_timezone(
            warsaw_coord, TimezoneOptions(date_time="2019-09-27T14:30:12Z")
        )

        if timezone_result:
            print("   Raw SDK Response:")
            print(json.dumps(timezone_result.model_dump(), indent=2, default=str))
            print("\n   Timezone Information:")
            print(f"   ID: {timezone_result.id}")
            print(f"   Name: {timezone_result.name}")
            print(f"   Local DateTime: {timezone_result.local_date_time}")
            print(f"   UTC DateTime: {timezone_result.utc_date_time}")
            print(f"   UTC Offset: {timezone_result.utc_offset / 1000}s")
            print(f"   Daylight Saving: {timezone_result.daylight_saving_time / 1000}s\n")

        # Example 4: Get Intersecting Regions (WKT Polygon)
        print("4. GET INTERSECTING REGIONS")
        print("   Finding municipalities that intersect a polygon...\n")

        wkt = "POLYGON((2.1 41.3,2.2 41.3,2.2 41.4,2.1 41.4,2.1 41.3))"
        region_results = reverse.get_intersecting_regions(wkt, "mun")

        print(f"   Found {len(region_results)} municipalities:")
        for index, result in enumerate(region_results[:5]):  # Show first 5
            print(f"   {index + 1}. {result.ge.name} ({result.ge.id})")
            if result.ge.subregion:
                print(f"      Subregion: {result.ge.subregion} ({result.ge.subregion_code})")
            if result.ge.region:
                print(f"      Region: {result.ge.region} ({result.ge.region_code})")
        if len(region_results) > 5:
            print(f"   ... and {len(region_results) - 5} more")

        # Example 5: Get Census Section (Spain Only)
        print("\n\n5. GET CENSUS SECTION (Spain Only)")
        print("   Getting census section for a coordinate in Madrid...\n")

        madrid_coord = Coordinate(lat=40.344689, lng=-3.653152)
        census_result = reverse.reverse_geocode(
            madrid_coord, ReverseGeocodeOptions(category="d00seccen")
        )

        if census_result:
            print("   Raw SDK Response:")
            print(json.dumps(census_result.model_dump(), indent=2, default=str))
            print("\n   Census Section Information:")
            if census_result.census_id:
                print(f"   Census ID: {census_result.census_id}")
            print(f"   POI ID: {census_result.ge.id}")
            print(f"   Name: {census_result.ge.name}")
            if census_result.ge.locality:
                print(
                    f"   Locality: {census_result.ge.locality} ({census_result.ge.locality_code})"
                )
            if census_result.ge.municipality:
                print(
                    f"   Municipality: {census_result.ge.municipality} ({census_result.ge.municipality_code})\n"
                )

        # Example 6: Get SIGPAC Parcel (Spain Only)
        print("6. GET SIGPAC AGRICULTURAL PARCEL (Spain Only)")
        print("   Getting SIGPAC parcel info for agricultural land...\n")

        sigpac_coord = Coordinate(lat=41.426362, lng=2.038241)
        sigpac_result = reverse.reverse_geocode(
            sigpac_coord, ReverseGeocodeOptions(category="d00sigpac")
        )

        if sigpac_result and sigpac_result.sigpac:
            print("   Raw SDK Response:")
            print(json.dumps(sigpac_result.model_dump(), indent=2, default=str))
            print("\n   SIGPAC Parcel Information:")
            print(f"   Parcel ID: {sigpac_result.sigpac.id}")
            print(f"   Municipality Code: {sigpac_result.sigpac.municipality_code}")
            print(f"   Land Usage: {sigpac_result.sigpac.usage}")
            print(f"   Extension: {sigpac_result.sigpac.extension_ha} Ha")
            if sigpac_result.sigpac.vulnerable_type:
                print(f"   Vulnerable Type: {sigpac_result.sigpac.vulnerable_type}")
            if sigpac_result.sigpac.vulnerable_code:
                print(f"   Vulnerable Code: {sigpac_result.sigpac.vulnerable_code}")

            print("\n   Geographic Information:")
            if sigpac_result.ge.locality:
                print(
                    f"   Locality: {sigpac_result.ge.locality} ({sigpac_result.ge.locality_code})"
                )
            if sigpac_result.ge.municipality:
                print(
                    f"   Municipality: {sigpac_result.ge.municipality} ({sigpac_result.ge.municipality_code})"
                )
            if sigpac_result.ge.region:
                print(f"   Region: {sigpac_result.ge.region} ({sigpac_result.ge.region_code})")

        print("\n=== All examples completed successfully ===")

    except Exception as e:
        print(f"Example failed: {e}")
        raise


if __name__ == "__main__":
    main()
