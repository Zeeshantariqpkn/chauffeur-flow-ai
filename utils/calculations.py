"""
DEMO PRICING ENGINE for ChauffeurFlow AI.
All calculations are fictional and for demonstration purposes only.
Replace with the company's actual rate card before production use.
"""

from datetime import datetime
from data.demo_data import DEMO_TODAY

# Demo distance matrix (approximate miles) — fictional
ROUTE_DISTANCES = {
    ("Glasgow Airport", "Gleneagles Hotel"): 52,
    ("Glasgow Airport", "St Andrews"): 78,
    ("Glasgow Airport", "Ayr"): 38,
    ("Glasgow Airport", "Perth"): 62,
    ("Glasgow Airport", "Glasgow City Centre"): 9,
    ("Glasgow Airport", "Edinburgh City Centre"): 48,
    ("Edinburgh Airport", "Glasgow City Centre"): 48,
    ("Edinburgh Airport", "Gleneagles Hotel"): 38,
    ("Edinburgh Airport", "Perth"): 45,
    ("Glasgow City Centre", "Edinburgh City Centre"): 45,
    ("Glasgow City Centre", "Loch Lomond"): 28,
    ("Glasgow City Centre", "Cameron House"): 25,
    ("Glasgow City Centre", "Turnberry"): 52,
    ("Glasgow City Centre", "OVO Hydro"): 2,
    ("Gleneagles Hotel", "Glasgow Airport"): 52,
    ("Gleneagles Hotel", "Edinburgh Airport"): 38,
}

DEFAULT_DISTANCE = 20

# Demo rate card (fictional)
BASE_FARE = 25.00
PER_MILE = 2.20
VEHICLE_ADJUSTMENT = {
    "Mercedes E-Class": 0.00,
    "Mercedes S-Class": 35.00,
    "Mercedes V-Class": 45.00,
}
RETURN_MULTIPLIER = 1.75
WAITING_RATE_PER_HOUR = 30.00


def estimate_distance(pickup: str, destination: str) -> float:
    """Estimate distance in miles for demo purposes."""
    for (p, d), miles in ROUTE_DISTANCES.items():
        if p.lower() in pickup.lower() and d.lower() in destination.lower():
            return float(miles)
    # Reverse direction
    for (p, d), miles in ROUTE_DISTANCES.items():
        if d.lower() in pickup.lower() and p.lower() in destination.lower():
            return float(miles)
    return float(DEFAULT_DISTANCE)


def calculate_quote(
    pickup: str,
    destination: str,
    vehicle: str,
    passengers: int = 1,
    luggage: int = 1,
    return_journey: bool = False,
    waiting_hours: float = 0.0,
):
    """
    DEMO PRICING ENGINE.
    Returns a transparent breakdown dictionary.
    All figures are fictional and for demonstration only.
    """
    distance = estimate_distance(pickup, destination)
    base = BASE_FARE
    distance_cost = distance * PER_MILE
    vehicle_adj = VEHICLE_ADJUSTMENT.get(vehicle, 0.0)
    return_adj = (base + distance_cost) * (RETURN_MULTIPLIER - 1) if return_journey else 0.0
    waiting_cost = waiting_hours * WAITING_RATE_PER_HOUR

    subtotal = base + distance_cost + vehicle_adj + return_adj + waiting_cost

    return {
        "distance_miles": round(distance, 1),
        "base_fare": round(base, 2),
        "distance_cost": round(distance_cost, 2),
        "vehicle_adjustment": round(vehicle_adj, 2),
        "return_adjustment": round(return_adj, 2),
        "waiting_cost": round(waiting_cost, 2),
        "subtotal": round(subtotal, 2),
        "estimated_total": round(subtotal, 2),
        "vehicle": vehicle,
        "passengers": passengers,
        "luggage": luggage,
    }


def format_quote_breakdown(breakdown: dict) -> list:
    """Return line items for display in a table."""
    lines = [
        ("Base fare", f"£{breakdown['base_fare']:.2f}"),
        (f"Distance ({breakdown['distance_miles']} miles)", f"£{breakdown['distance_cost']:.2f}"),
        (f"Vehicle adjustment ({breakdown['vehicle']})", f"£{breakdown['vehicle_adjustment']:.2f}"),
    ]
    if breakdown["return_adjustment"] > 0:
        lines.append(("Return journey adjustment", f"£{breakdown['return_adjustment']:.2f}"))
    if breakdown["waiting_cost"] > 0:
        lines.append(("Waiting time", f"£{breakdown['waiting_cost']:.2f}"))
    lines.append(("Estimated total", f"£{breakdown['estimated_total']:.2f}"))
    return lines


def days_since(date_str: str) -> int:
    """Calculate days since a given date using DEMO_TODAY as reference."""
    try:
        d = datetime.strptime(date_str, "%Y-%m-%d")
        return (DEMO_TODAY - d).days
    except Exception:
        return 0


def format_date_uk(date_str: str) -> str:
    """Format a YYYY-MM-DD string as e.g. '18 September 2026'."""
    try:
        d = datetime.strptime(date_str, "%Y-%m-%d")
        return d.strftime("%d %B %Y").lstrip("0")
    except Exception:
        return date_str