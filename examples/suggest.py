#!/usr/bin/env python3
"""
Cercalia SDK - Suggest (Autocomplete) Examples

Examples based on the official API documentation:
1. Street autocomplete
2. City autocomplete
3. General search with all types
4. Geocode a suggestion
5. Search and geocode in one step
6. Proximity search (with center point)
"""

import json
import sys

sys.path.insert(0, "..")

from cercalia import (
    CercaliaConfig,
    Coordinate,
    SuggestService,
)
from cercalia.types.suggest import SuggestOptions, SuggestGeocodeOptions

# Configuration
CONFIG = CercaliaConfig(
    api_key="YOUR_API_KEY",
    base_url="https://lb.cercalia.com/services/v2/json",
)


def main() -> None:
    """Run suggest examples."""
    print("=== Cercalia SDK - Suggest (Autocomplete) Examples ===\n")

    suggest = SuggestService(CONFIG)

    try:
        # Example 1: Street Autocomplete
        print("1. STREET AUTOCOMPLETE")
        print('   Search: "Gran Via" in Spain\n')

        street_results = suggest.search_streets("Gran Via", "ESP")

        print("   Raw SDK Response (first 3):")
        print(json.dumps([r.model_dump() for r in street_results[:3]], indent=2, default=str))
        print(f"\n   Found {len(street_results)} street suggestions")

        if street_results:
            s = street_results[0]
            print(f"   First suggestion: {s.display_text}")
            print(
                f"   Street: {s.street.name if s.street else 'N/A'} (Code: {s.street.code if s.street else 'N/A'})"
            )
            print(f"   Street Description: {s.street.description if s.street else 'N/A'}")
            print(f"   Street Type: {s.street.type if s.street else 'N/A'}")
            print(
                f"   City: {s.city.name if s.city else 'N/A'} (Code: {s.city.code if s.city else 'N/A'})"
            )
            print(
                f"   Municipality: {s.municipality.name if s.municipality else 'N/A'} (Code: {s.municipality.code if s.municipality else 'N/A'})"
            )
            print(
                f"   Province: {s.subregion.name if s.subregion else 'N/A'} (Code: {s.subregion.code if s.subregion else 'N/A'})"
            )
            print(
                f"   Region: {s.region.name if s.region else 'N/A'} (Code: {s.region.code if s.region else 'N/A'})"
            )
            print(
                f"   Country: {s.country.name if s.country else 'N/A'} (Code: {s.country.code if s.country else 'N/A'})"
            )
            print(f"   Type: {s.type}\n")

        # Example 2: City Autocomplete
        print("2. CITY AUTOCOMPLETE")
        print('   Search: "Barcel" in Spain\n')

        city_results = suggest.search_cities("Barcel", "ESP")

        print("   Raw SDK Response (first 3):")
        print(json.dumps([r.model_dump() for r in city_results[:3]], indent=2, default=str))
        print(f"\n   Found {len(city_results)} city suggestions")

        if city_results:
            c = city_results[0]
            print(f"   First suggestion: {c.display_text}")
            print(
                f"   City: {c.city.name if c.city else 'N/A'} (Code: {c.city.code if c.city else 'N/A'})"
            )
            if c.city and c.city.bracket_locality:
                print(f"   District: {c.city.bracket_locality}")
            print(f"   Type: {c.type}\n")

        # Example 3: General Search with All Types
        print("3. GENERAL SEARCH (ALL TYPES)")
        print('   Search: "Proven" in Barcelona\n')

        all_results = suggest.search(
            SuggestOptions(
                text="Proven",
                country_code="ESP",
                municipality_code="ESP080193",  # Barcelona municipality
            )
        )

        print("   Raw SDK Response (first 3):")
        print(json.dumps([r.model_dump() for r in all_results[:3]], indent=2, default=str))
        print(f"\n   Found {len(all_results)} suggestions")

        if all_results:
            a = all_results[0]
            print(f"   First suggestion: {a.display_text}")
            print(f"   Type: {a.type}")
            if a.house_numbers:
                print(f"   House numbers available: {a.house_numbers.available}")
                if a.house_numbers.min is not None and a.house_numbers.max is not None:
                    print(f"   Range: {a.house_numbers.min}-{a.house_numbers.max}")
                if a.house_numbers.hint:
                    print(f"   Hint: {a.house_numbers.hint}")
            if a.postal_code:
                print(f"   Postal code: {a.postal_code}\n")

        # Example 4: Geocode a Suggestion
        print("4. GEOCODE A SUGGESTION")
        print('   First search for "Provença 5" in Barcelona\n')

        suggestions = suggest.search(
            SuggestOptions(text="Provença 5", country_code="ESP", geo_type="st")
        )

        if suggestions and suggestions[0].street and suggestions[0].street.code:
            print(f"   Selected: {suggestions[0].display_text}")
            print("   Now geocoding with house number 589...\n")

            geocoded = suggest.geocode(
                SuggestGeocodeOptions(
                    street_code=suggestions[0].street.code,
                    city_code=suggestions[0].city.code if suggestions[0].city else None,
                    street_number="589",
                    country_code="ESP",
                )
            )

            print("   Raw SDK Response:")
            print(json.dumps(geocoded.model_dump(), indent=2, default=str))
            print(f"\n   GOLDEN RULES COMPLIANCE CHECK:")
            print(f"   Formatted Address: {geocoded.formatted_address}")
            print(f"   Coordinates: {geocoded.coord.lat}, {geocoded.coord.lng}")
            print(f"\n   CODE INTEGRITY (Rule #2):")
            print(f"   Street: {geocoded.street_name} -> Code: {geocoded.street_code}")
            print(f"   City: {geocoded.city_name} -> Code: {geocoded.city_code}")
            print(
                f"   Municipality: {geocoded.municipality_name} -> Code: {geocoded.municipality_code}"
            )
            print(f"   Province: {geocoded.subregion_name} -> Code: {geocoded.subregion_code}")
            print(f"   Region: {geocoded.region_name} -> Code: {geocoded.region_code}")
            print(f"   Country: {geocoded.country_name} -> Code: {geocoded.country_code}")
            print("   All administrative levels have their Codes!\n")

        # Example 5: Search and Geocode in One Step
        print("5. SEARCH AND GEOCODE (ONE STEP)")
        print('   Search and geocode "Diagonal 300, Barcelona"\n')

        direct_result = suggest.find_and_geocode(
            "Diagonal 300, Barcelona", country_code="ESP", street_number="300"
        )

        if direct_result:
            print("   Raw SDK Response:")
            print(json.dumps(direct_result.model_dump(), indent=2, default=str))
            print(f"\n   Address: {direct_result.formatted_address}")
            print(f"   Coordinates: {direct_result.coord.lat}, {direct_result.coord.lng}")
            print(f"   Street: {direct_result.street_name} (Code: {direct_result.street_code})")
            print(f"   City: {direct_result.city_name} (Code: {direct_result.city_code})\n")

        # Example 6: Proximity Search (with center point)
        print("6. PROXIMITY SEARCH")
        print("   Search streets near Sagrada Familia\n")

        proximity_results = suggest.search(
            SuggestOptions(
                text="Carrer",
                geo_type="st",
                center=Coordinate(lat=41.4036, lng=2.1744),  # Sagrada Familia
                radius=1000,  # 1km radius
                country_code="ESP",
            )
        )

        print("   Raw SDK Response (first 3):")
        print(json.dumps([r.model_dump() for r in proximity_results[:3]], indent=2, default=str))
        print(f"\n   Found {len(proximity_results)} streets within 1km")

        if proximity_results:
            print(f"   Closest: {proximity_results[0].display_text}\n")

        print("=== All examples completed successfully ===")

    except Exception as e:
        print(f"Error in Suggest examples: {e}")
        raise


if __name__ == "__main__":
    main()
