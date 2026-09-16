"""
AI utilities for ChauffeurFlow AI.
Works without any API key using a deterministic local fallback.
Optionally uses Hugging Face Inference API if HF_API_TOKEN is set.
"""

import os
import re
import json
from datetime import datetime

from utils import database
from data.demo_data import DEMO_TODAY


# ---------------------------------------------------------------------------
# Optional Hugging Face integration
# ---------------------------------------------------------------------------

HF_API_TOKEN = os.environ.get("HF_API_TOKEN", "")
HF_MODEL = "mistralai/Mistral-7B-Instruct-v0.2"


def _try_hf_generate(prompt: str) -> str | None:
    """Attempt to generate text via Hugging Face. Returns None on any failure."""
    if not HF_API_TOKEN:
        return None
    try:
        import requests
        resp = requests.post(
            f"https://api-inference.huggingface.co/models/{HF_MODEL}",
            headers={"Authorization": f"Bearer {HF_API_TOKEN}"},
            json={"inputs": prompt, "parameters": {"max_new_tokens": 200, "temperature": 0.7}},
            timeout=20,
        )
        if resp.status_code == 200:
            data = resp.json()
            if isinstance(data, list) and data:
                return data[0].get("generated_text", "").strip()
    except Exception:
        pass
    return None


# ---------------------------------------------------------------------------
# Deterministic enquiry parser
# ---------------------------------------------------------------------------

def parse_enquiry_text(text: str) -> dict:
    """
    Parse a free-text customer enquiry into structured fields.
    Deterministic, no API required.
    """
    text_lower = text.lower()
    result = {
        "service": "Airport Transfer",
        "airport": None,
        "arrival_time": None,
        "date": None,
        "passengers": None,
        "destination": None,
        "luggage": "No",
        "suggested_vehicle": "Mercedes E-Class",
        "pickup": None,
        "notes": text.strip(),
    }

    # Airport detection
    if "edinburgh airport" in text_lower:
        result["airport"] = "Edinburgh Airport"
        result["pickup"] = "Edinburgh Airport"
    elif "glasgow airport" in text_lower:
        result["airport"] = "Glasgow Airport"
        result["pickup"] = "Glasgow Airport"

    # Time detection (e.g. 7:30pm, 19:30, 7pm)
    time_match = re.search(r"(\d{1,2})[:.](\d{2})\s*(am|pm)?", text_lower)
    if time_match:
        hour = int(time_match.group(1))
        minute = int(time_match.group(2))
        meridiem = time_match.group(3)
        if meridiem == "pm" and hour < 12:
            hour += 12
        elif meridiem == "am" and hour == 12:
            hour = 0
        result["arrival_time"] = f"{hour:02d}:{minute:02d}"
    else:
        simple_time = re.search(r"(\d{1,2})\s*(am|pm)", text_lower)
        if simple_time:
            hour = int(simple_time.group(1))
            meridiem = simple_time.group(2)
            if meridiem == "pm" and hour < 12:
                hour += 12
            result["arrival_time"] = f"{hour:02d}:00"

    # Date detection (e.g. 22 September, 22 Sep)
    months = {
        "january": "01", "february": "02", "march": "03", "april": "04",
        "may": "05", "june": "06", "july": "07", "august": "08",
        "september": "09", "october": "10", "november": "11", "december": "12",
    }
    date_match = re.search(r"(\d{1,2})\s*(st|nd|rd|th)?\s+([a-z]+)", text_lower)
    if date_match:
        day = int(date_match.group(1))
        month_name = date_match.group(3)
        if month_name in months:
            month = months[month_name]
            year = DEMO_TODAY.year
            result["date"] = f"{year}-{month}-{day:02d}"

    # Passenger count
    pax_match = re.search(r"(\d+)\s*(of us|passengers|people|pax|adults)", text_lower)
    if pax_match:
        result["passengers"] = int(pax_match.group(1))

    # Destination detection
    destinations = [
        "Gleneagles", "St Andrews", "Loch Lomond", "Edinburgh", "Glasgow",
        "Ayr", "Perth", "Cameron House", "Turnberry", "OVO Hydro",
    ]
    for dest in destinations:
        if dest.lower() in text_lower:
            result["destination"] = dest
            break

    # Luggage
    if "luggage" in text_lower or "bags" in text_lower or "suitcases" in text_lower:
        result["luggage"] = "Yes"

    # Service type
    if "wedding" in text_lower:
        result["service"] = "Wedding"
    elif "golf" in text_lower:
        result["service"] = "Golf Trip"
    elif "concert" in text_lower or "event" in text_lower:
        result["service"] = "Concert/Event"
    elif "corporate" in text_lower or "meeting" in text_lower:
        result["service"] = "Corporate Travel"
    elif result["airport"]:
        result["service"] = "Airport Transfer"

    # Suggested vehicle based on passengers and luggage
    pax = result["passengers"] or 1
    if pax >= 5 or (result["luggage"] == "Yes" and pax >= 4):
        result["suggested_vehicle"] = "Mercedes V-Class"
    elif pax >= 3:
        result["suggested_vehicle"] = "Mercedes S-Class"
    else:
        result["suggested_vehicle"] = "Mercedes E-Class"

    return result


# ---------------------------------------------------------------------------
# Deterministic chat assistant
# ---------------------------------------------------------------------------

def answer_question(question: str) -> str:
    """
    Answer a natural-language operations question using the demo database.
    Deterministic — no API key required.
    """
    q = question.lower().strip()
    bookings = database.get_bookings()
    quotes = database.get_quotes()
    drivers = database.get_drivers()
    payments = database.get_payments()
    transfers = database.get_airport_transfers()
    customers = database.get_customers()

    # --- Booking attention ---
    if "attention" in q or "need" in q and "booking" in q or "today" in q and "booking" in q:
        pending = [b for b in bookings if b["status"] in ("Pending", "Confirmed") and b["date"] == "2026-09-18"]
        if pending:
            lines = ["**Bookings needing attention today:**"]
            for b in pending[:6]:
                lines.append(f"- `{b['id']}` — {b['customer']} — {b['pickup']} → {b['destination']} at {b['time']} — *{b['status']}*")
            return "\n".join(lines)
        return "No bookings currently require attention. Everything is on track."

    # --- Quotes without response ---
    if "quote" in q and ("response" in q or "not received" in q or "waiting" in q or "outstanding" in q):
        awaiting = [x for x in quotes if x["stage"] == "Awaiting Response"]
        if awaiting:
            lines = ["**Quotes awaiting customer response:**"]
            for x in awaiting:
                lines.append(f"- `{x['id']}` — {x['customer']} — {x['journey']} — **£{x['value']:.0f}** — {x['days_since']} days since sent")
            return "\n".join(lines)
        return "No quotes are currently awaiting a response."

    # --- Tomorrow's airport transfers ---
    if "tomorrow" in q and ("airport" in q or "transfer" in q):
        tomorrow = "2026-09-19"
        tomorrow_transfers = [t for t in transfers if t["date"] == tomorrow]
        if tomorrow_transfers:
            lines = [f"**Tomorrow's airport transfers ({tomorrow}):**"]
            for t in tomorrow_transfers:
                lines.append(f"- `{t['flight']}` — {t['type']} at {t['time']} — {t['passenger']} — {t['pickup']} → {t['destination']} — {t['vehicle']} — Driver: {t['driver']}")
            return "\n".join(lines)
        return "No airport transfers scheduled for tomorrow."

    # --- Outstanding balances ---
    if "balance" in q or "outstanding" in q or "owe" in q or "unpaid" in q:
        due = [p for p in payments if p["balance"] > 0]
        if due:
            lines = ["**Customers with outstanding balances:**"]
            for p in due:
                lines.append(f"- {p['customer']} — Invoice {p['invoice']} — Balance **£{p['balance']:.0f}** ({p['status']})")
            return "\n".join(lines)
        return "No outstanding balances. All invoices are settled."

    # --- Draft a follow-up for a named customer ---
    if "draft" in q and "follow" in q:
        # Find a named customer in the question
        for c in customers:
            if c["name"].split()[0].lower() in q:
                quote = next((x for x in quotes if x["customer"] == c["name"]), None)
                if quote:
                    return (
                        f"Hi {c['name'].split()[0]}, just checking in regarding your chauffeur "
                        f"transfer for {quote['journey']} on {quote['date']}. "
                        f"Please let us know if you'd like us to reserve the vehicle for you."
                    )
                return f"Hi {c['name'].split()[0]}, just following up on your recent enquiry. Please let us know if we can assist."
        return "Please specify a customer name for the follow-up draft."

    # --- Drivers available at a time ---
    if "driver" in q and ("available" in q or "free" in q):
        available = [d for d in drivers if d["status"] == "Available"]
        if available:
            lines = ["**Drivers currently available:**"]
            for d in available:
                lines.append(f"- {d['name']} — {d['vehicle']} — next pickup {d['next_pickup']}")
            return "\n".join(lines)
        return "No drivers are currently available."

    # --- Revenue ---
    if "revenue" in q or "turnover" in q or "sales" in q:
        today = sum(b["value"] for b in bookings if b["date"] == "2026-09-18" and b["status"] != "Cancelled")
        week = sum(b["value"] for b in bookings)
        return (
            f"**Revenue summary:**\n"
            f"- Today: **£{today:,.0f}**\n"
            f"- Total in demo database: **£{week:,.0f}**"
        )

    # --- Bookings for a specific customer ---
    for c in customers:
        if c["name"].lower() in q or c["name"].split()[0].lower() in q:
            customer_bookings = [b for b in bookings if b["customer"] == c["name"]]
            if customer_bookings:
                lines = [f"**Bookings for {c['name']}:**"]
                for b in customer_bookings:
                    lines.append(f"- `{b['id']}` — {b['date']} at {b['time']} — {b['pickup']} → {b['destination']} — {b['status']}")
                return "\n".join(lines)
            return f"{c['name']} has no bookings in the system."

    # --- Fallback ---
    return (
        "I can help with questions about:\n"
        "- Bookings needing attention today\n"
        "- Quotes awaiting response\n"
        "- Tomorrow's airport transfers\n"
        "- Customers with outstanding balances\n"
        "- Drafting follow-up messages\n"
        "- Available drivers\n"
        "- Revenue summaries\n\n"
        "Try asking, for example: *\"Which quotes have not received a response?\"*"
    )


# ---------------------------------------------------------------------------
# Follow-up message generator
# ---------------------------------------------------------------------------

def generate_followup_message(customer: str, quote_id: str, journey: str, days: int) -> str:
    """Generate a professional demo follow-up message."""
    first_name = customer.split()[0]
    if days <= 1:
        opener = "Just checking in"
    elif days <= 3:
        opener = "Following up on your recent enquiry"
    else:
        opener = "I wanted to follow up once more"

    message = (
        f"Hi {first_name},\n\n"
        f"{opener} regarding your chauffeur transfer for {journey} "
        f"(quote {quote_id}). Please let us know if you'd like us to reserve "
        f"the vehicle for you — we'd be delighted to assist.\n\n"
        f"Kind regards,\nGlasgow Luxury Transfer Ltd"
    )
    return message


def generate_review_request(customer: str, journey: str, amount: float) -> str:
    """Generate a review request message after trip completion."""
    first_name = customer.split()[0]
    return (
        f"Hi {first_name},\n\n"
        f"Thank you for choosing us for your recent journey ({journey}). "
        f"We hope you had a comfortable and enjoyable experience.\n\n"
        f"If you have a moment, we'd be grateful if you could leave a short review. "
        f"It helps us continue to provide a high standard of service.\n\n"
        f"Kind regards,\nGlasgow Luxury Transfer Ltd"
    )