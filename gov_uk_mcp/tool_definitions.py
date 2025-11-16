"""Tool definitions and registrations for Gov.uk MCP Server."""
from typing import Any

from gov_uk_mcp.registry import ToolRegistry

RATE_LIMIT_CONFIG: dict[str, dict[str, Any]] = {
    "search_companies": {
        "rate_limit_key": "companies_house",
        "requests_per_minute": 120,
    },
    "get_company": {
        "rate_limit_key": "companies_house",
        "requests_per_minute": 120,
    },
    "get_company_officers": {
        "rate_limit_key": "companies_house",
        "requests_per_minute": 120,
    },
    "get_company_filing_history": {
        "rate_limit_key": "companies_house",
        "requests_per_minute": 120,
    },
    "lookup_postcode": {
        "rate_limit_key": "postcodes_io",
    },
    "nearest_postcodes": {
        "rate_limit_key": "postcodes_io",
    },
    "search_food_establishments": {
        "rate_limit_key": "food_standards",
    },
    "get_bank_holidays": {
        "rate_limit_key": "govuk_bank_holidays",
    },
    "search_govuk": {
        "rate_limit_key": "govuk_search",
    },
    "get_flood_warnings": {
        "rate_limit_key": "environment_agency",
    },
    "get_crime_by_postcode": {
        "rate_limit_key": "police_api",
    },
    "search_epc_by_postcode": {
        "rate_limit_key": "epc",
    },
    "find_courts": {
        "rate_limit_key": "hmcts",
    },
    "search_charities": {
        "rate_limit_key": "charity_commission",
    },
    "get_charity": {
        "rate_limit_key": "charity_commission",
    },
    "find_gp_surgeries": {
        "rate_limit_key": "nhs",
    },
    "find_hospitals": {
        "rate_limit_key": "nhs",
    },
    "find_pharmacies": {
        "rate_limit_key": "nhs",
    },
    "get_tube_status": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "get_line_status": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "plan_journey": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "get_bike_points": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "get_road_status": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "search_stops": {
        "rate_limit_key": "tfl",
        "requests_per_minute": 500,
    },
    "search_legislation": {
        "rate_limit_key": "legislation",
    },
    "search_cqc_providers": {
        "rate_limit_key": "cqc",
    },
    "get_cqc_provider": {
        "rate_limit_key": "cqc",
    },
    "find_mp": {
        "rate_limit_key": "parliament",
    },
    "search_hansard": {
        "rate_limit_key": "parliament",
    },
    "get_voting_record": {
        "rate_limit_key": "parliament",
    },
    "search_divisions": {
        "rate_limit_key": "parliament",
    },
    "search_questions": {
        "rate_limit_key": "parliament",
    },
    "get_questions_by_mp": {
        "rate_limit_key": "parliament",
    },
}

def _rate_limit_kwargs(tool_name: str) -> dict[str, Any]:
    """Return keyword arguments for rate limiting configuration."""
    return RATE_LIMIT_CONFIG.get(tool_name, {})

# Import all tool functions
from gov_uk_mcp.tools.companies_house import (
    search_companies,
    get_company,
    get_company_officers,
    get_company_filing_history
)
from gov_uk_mcp.tools.postcode import lookup_postcode, nearest_postcodes
from gov_uk_mcp.tools.food_hygiene import search_food_establishments
from gov_uk_mcp.tools.bank_holidays import get_bank_holidays
from gov_uk_mcp.tools.search import search_govuk
from gov_uk_mcp.tools.flood_warnings import get_flood_warnings
from gov_uk_mcp.tools.police_crime import get_crime_by_postcode
from gov_uk_mcp.tools.epc import search_epc_by_postcode
from gov_uk_mcp.tools.courts import find_courts
from gov_uk_mcp.tools.charity import search_charities, get_charity
from gov_uk_mcp.tools.nhs import find_gp_surgeries, find_hospitals, find_pharmacies
from gov_uk_mcp.tools.transport import (
    get_tube_status,
    get_line_status,
    plan_journey,
    get_bike_points,
    get_road_status,
    search_stops
)
from gov_uk_mcp.tools.legislation import search_legislation
from gov_uk_mcp.tools.cqc import search_cqc_providers, get_cqc_provider
from gov_uk_mcp.tools.mps import find_mp
from gov_uk_mcp.tools.hansard import search_hansard
from gov_uk_mcp.tools.voting import get_voting_record, search_divisions
from gov_uk_mcp.tools.parliamentary_questions import search_questions, get_questions_by_mp


# Register all tools
ToolRegistry.register(
    name="search_companies",
    description="Search for UK companies by name using Companies House API.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Company name to search for"
            },
            "items_per_page": {
                "type": "integer",
                "description": "Number of results to return (default: 20)",
                "default": 20
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_companies"),
)(search_companies)

ToolRegistry.register(
    name="get_company",
    description="Get detailed company information by company number from Companies House.",
    input_schema={
        "type": "object",
        "properties": {
            "company_number": {
                "type": "string",
                "description": "Company number (e.g., 12345678)"
            }
        },
        "required": ["company_number"]
    },
    **_rate_limit_kwargs("get_company"),
)(get_company)

ToolRegistry.register(
    name="get_company_officers",
    description="Get list of company officers (directors, secretaries) by company number.",
    input_schema={
        "type": "object",
        "properties": {
            "company_number": {
                "type": "string",
                "description": "Company number (e.g., 12345678)"
            }
        },
        "required": ["company_number"]
    },
    **_rate_limit_kwargs("get_company_officers"),
)(get_company_officers)

ToolRegistry.register(
    name="get_company_filing_history",
    description="Get company filing history by company number from Companies House.",
    input_schema={
        "type": "object",
        "properties": {
            "company_number": {
                "type": "string",
                "description": "Company number (e.g., 12345678)"
            },
            "items_per_page": {
                "type": "integer",
                "description": "Number of results to return (default: 20)",
                "default": 20
            }
        },
        "required": ["company_number"]
    },
    **_rate_limit_kwargs("get_company_filing_history"),
)(get_company_filing_history)

ToolRegistry.register(
    name="lookup_postcode",
    description="Look up UK postcode details including location, council, constituency, and coordinates.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode (e.g., SW1A 1AA)"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("lookup_postcode"),
)(lookup_postcode)

ToolRegistry.register(
    name="nearest_postcodes",
    description="Find nearest postcodes to a given UK postcode.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode (e.g., SW1A 1AA)"
            },
            "limit": {
                "type": "integer",
                "description": "Number of nearest postcodes to return (default: 10)",
                "default": 10
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("nearest_postcodes"),
)(nearest_postcodes)

ToolRegistry.register(
    name="search_food_establishments",
    description="Search for food establishments and their hygiene ratings by name, postcode, or local authority.",
    input_schema={
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Business name to search for"
            },
            "postcode": {
                "type": "string",
                "description": "Postcode to search in"
            },
            "local_authority": {
                "type": "string",
                "description": "Local authority ID"
            }
        }
    },
    **_rate_limit_kwargs("search_food_establishments"),
)(search_food_establishments)

ToolRegistry.register(
    name="get_bank_holidays",
    description="Get UK bank holidays. Can filter by country (england-and-wales, scotland, northern-ireland).",
    input_schema={
        "type": "object",
        "properties": {
            "country": {
                "type": "string",
                "description": "Country to get holidays for (optional)",
                "enum": ["england-and-wales", "scotland", "northern-ireland"]
            }
        }
    },
    **_rate_limit_kwargs("get_bank_holidays"),
)(get_bank_holidays)

ToolRegistry.register(
    name="search_govuk",
    description="Search gov.uk content for guidance, policy documents, and other government information.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query"
            },
            "count": {
                "type": "integer",
                "description": "Number of results to return (default: 10)",
                "default": 10
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_govuk"),
)(search_govuk)

ToolRegistry.register(
    name="get_flood_warnings",
    description="Get active flood warnings for England. Can filter by postcode or area.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "Postcode to search for (optional)"
            },
            "area": {
                "type": "string",
                "description": "Area name to search for (optional)"
            }
        }
    },
    **_rate_limit_kwargs("get_flood_warnings"),
)(get_flood_warnings)

ToolRegistry.register(
    name="get_crime_by_postcode",
    description="Get street-level crime data for a postcode area.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("get_crime_by_postcode"),
)(get_crime_by_postcode)

ToolRegistry.register(
    name="search_epc_by_postcode",
    description="Search for Energy Performance Certificates by postcode. Returns energy ratings (A-G) and property details.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("search_epc_by_postcode"),
)(search_epc_by_postcode)

ToolRegistry.register(
    name="find_courts",
    description="Find courts by postcode or name. Returns court details, types, and contact information.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            },
            "name": {
                "type": "string",
                "description": "Court name to search for"
            }
        }
    },
    **_rate_limit_kwargs("find_courts"),
)(find_courts)

ToolRegistry.register(
    name="search_charities",
    description="Search for registered charities by name.",
    input_schema={
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Charity name to search for"
            }
        },
        "required": ["name"]
    },
    **_rate_limit_kwargs("search_charities"),
)(search_charities)

ToolRegistry.register(
    name="get_charity",
    description="Get detailed charity information by registration number.",
    input_schema={
        "type": "object",
        "properties": {
            "charity_number": {
                "type": "string",
                "description": "Charity registration number"
            }
        },
        "required": ["charity_number"]
    },
    **_rate_limit_kwargs("get_charity"),
)(get_charity)

ToolRegistry.register(
    name="find_gp_surgeries",
    description="Find GP surgeries near a postcode.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("find_gp_surgeries"),
)(find_gp_surgeries)

ToolRegistry.register(
    name="find_hospitals",
    description="Find hospitals near a postcode.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("find_hospitals"),
)(find_hospitals)

ToolRegistry.register(
    name="find_pharmacies",
    description="Find pharmacies near a postcode.",
    input_schema={
        "type": "object",
        "properties": {
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        },
        "required": ["postcode"]
    },
    **_rate_limit_kwargs("find_pharmacies"),
)(find_pharmacies)

ToolRegistry.register(
    name="get_tube_status",
    description="Get current status of all London Underground lines.",
    input_schema={
        "type": "object",
        "properties": {}
    },
    **_rate_limit_kwargs("get_tube_status"),
)(get_tube_status)

ToolRegistry.register(
    name="get_line_status",
    description="Get status for a specific London Underground line.",
    input_schema={
        "type": "object",
        "properties": {
            "line_id": {
                "type": "string",
                "description": "Line ID (e.g., 'central', 'northern', 'piccadilly')"
            }
        },
        "required": ["line_id"]
    },
    **_rate_limit_kwargs("get_line_status"),
)(get_line_status)

ToolRegistry.register(
    name="plan_journey",
    description="Plan a journey between two locations in London using public transport. Returns multiple journey options with step-by-step directions.",
    input_schema={
        "type": "object",
        "properties": {
            "from_location": {
                "type": "string",
                "description": "Starting point (postcode, station name, or address)"
            },
            "to_location": {
                "type": "string",
                "description": "Destination (postcode, station name, or address)"
            },
            "via": {
                "type": "string",
                "description": "Optional intermediate stop"
            },
            "time": {
                "type": "string",
                "description": "Optional time for journey (ISO format or HH:MM)"
            },
            "time_is_arrival": {
                "type": "boolean",
                "description": "If true, time is arrival time; if false, departure time (default: false)",
                "default": False
            }
        },
        "required": ["from_location", "to_location"]
    },
    **_rate_limit_kwargs("plan_journey"),
)(plan_journey)

ToolRegistry.register(
    name="get_bike_points",
    description="Get Santander Cycles (bike sharing) docking stations in London. Shows bikes available and empty docks.",
    input_schema={
        "type": "object",
        "properties": {
            "lat": {
                "type": "number",
                "description": "Latitude for location search (optional)"
            },
            "lon": {
                "type": "number",
                "description": "Longitude for location search (required if lat provided)"
            },
            "radius": {
                "type": "integer",
                "description": "Search radius in meters (default: 500)",
                "default": 500
            }
        }
    },
    **_rate_limit_kwargs("get_bike_points"),
)(get_bike_points)

ToolRegistry.register(
    name="get_road_status",
    description="Get current status of major roads in London (A roads, motorways). Shows traffic conditions and closures.",
    input_schema={
        "type": "object",
        "properties": {
            "road_ids": {
                "type": "string",
                "description": "Comma-separated road IDs (e.g., 'A2,A40,M25')"
            }
        },
        "required": ["road_ids"]
    },
    **_rate_limit_kwargs("get_road_status"),
)(get_road_status)

ToolRegistry.register(
    name="search_stops",
    description="Search for bus stops, tube stations, DLR stations, and other public transport stops in London.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term (station name, postcode, area)"
            },
            "modes": {
                "type": "string",
                "description": "Optional comma-separated transport modes (tube,bus,dlr,overground,elizabeth-line,tram)"
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_stops"),
)(search_stops)

ToolRegistry.register(
    name="search_legislation",
    description="Search UK legislation by keyword.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query"
            },
            "limit": {
                "type": "integer",
                "description": "Number of results (default: 20)",
                "default": 20
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_legislation"),
)(search_legislation)

ToolRegistry.register(
    name="search_cqc_providers",
    description="Search for CQC registered care providers by name or postcode.",
    input_schema={
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Provider name"
            },
            "postcode": {
                "type": "string",
                "description": "UK postcode"
            }
        }
    },
    **_rate_limit_kwargs("search_cqc_providers"),
)(search_cqc_providers)

ToolRegistry.register(
    name="get_cqc_provider",
    description="Get detailed CQC ratings and information for a care provider.",
    input_schema={
        "type": "object",
        "properties": {
            "location_id": {
                "type": "string",
                "description": "CQC location ID"
            }
        },
        "required": ["location_id"]
    },
    **_rate_limit_kwargs("get_cqc_provider"),
)(get_cqc_provider)

ToolRegistry.register(
    name="find_mp",
    description="Find MP by name, constituency, or postcode. Returns MP details including party and constituency.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "MP name, constituency name, or UK postcode"
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("find_mp"),
)(find_mp)

ToolRegistry.register(
    name="search_hansard",
    description="Search parliamentary debates in Hansard (2015-present). Returns debate transcripts and speeches.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term"
            },
            "date_from": {
                "type": "string",
                "description": "Start date (YYYY-MM-DD format, optional)"
            },
            "date_to": {
                "type": "string",
                "description": "End date (YYYY-MM-DD format, optional)"
            },
            "speaker": {
                "type": "string",
                "description": "Filter by speaker name (optional)"
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_hansard"),
)(search_hansard)

ToolRegistry.register(
    name="get_voting_record",
    description="Get voting record for an MP. Shows how they voted on specific bills or recent voting history.",
    input_schema={
        "type": "object",
        "properties": {
            "mp_name_or_id": {
                "type": "string",
                "description": "MP name or member ID"
            },
            "division_id": {
                "type": "string",
                "description": "Specific division ID (optional)"
            },
            "limit": {
                "type": "integer",
                "description": "Number of recent votes to return (default: 20)",
                "default": 20
            }
        },
        "required": ["mp_name_or_id"]
    },
    **_rate_limit_kwargs("get_voting_record"),
)(get_voting_record)

ToolRegistry.register(
    name="search_divisions",
    description="Search parliamentary divisions (votes) by keyword.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term"
            },
            "limit": {
                "type": "integer",
                "description": "Number of results (default: 20)",
                "default": 20
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_divisions"),
)(search_divisions)

ToolRegistry.register(
    name="search_questions",
    description="Search parliamentary written questions and answers.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term"
            },
            "mp_name": {
                "type": "string",
                "description": "Filter by MP name (optional)"
            },
            "department": {
                "type": "string",
                "description": "Filter by government department (optional)"
            },
            "limit": {
                "type": "integer",
                "description": "Number of results (default: 20)",
                "default": 20
            }
        },
        "required": ["query"]
    },
    **_rate_limit_kwargs("search_questions"),
)(search_questions)

ToolRegistry.register(
    name="get_questions_by_mp",
    description="Get all parliamentary questions asked by a specific MP.",
    input_schema={
        "type": "object",
        "properties": {
            "mp_name": {
                "type": "string",
                "description": "MP name"
            },
            "limit": {
                "type": "integer",
                "description": "Number of results (default: 20)",
                "default": 20
            }
        },
        "required": ["mp_name"]
    },
    **_rate_limit_kwargs("get_questions_by_mp"),
)(get_questions_by_mp)
