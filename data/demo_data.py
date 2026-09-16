


## 3. `data/demo_data.py`

"""
Deterministic fictional demo data for ChauffeurFlow AI.
All names, addresses, phone numbers, and pricing are fictional.
No real GLT customer data is used.
"""

from datetime import datetime, timedelta

# Reference "today" for the demo — deterministic, not tied to real time
DEMO_TODAY = datetime(2026, 9, 18)

# ---------------------------------------------------------------------------
# CUSTOMERS (15)
# ---------------------------------------------------------------------------
CUSTOMERS = [
    {"id": 1,  "name": "James Wilson",        "email": "james.wilson@example.com",     "phone": "+44 7700 900101", "type": "Leisure",   "preferred_vehicle": "Mercedes S-Class", "notes": "Prefers quiet ride, no calls.",           "last_contact": "2026-09-15"},
    {"id": 2,  "name": "Sarah Mitchell",      "email": "sarah.mitchell@example.com",   "phone": "+44 7700 900102", "type": "Corporate", "preferred_vehicle": "Mercedes E-Class", "notes": "Books weekly Edinburgh transfers.",       "last_contact": "2026-09-17"},
    {"id": 3,  "name": "Northstar Consulting","email": "travel@northstar.example.com", "phone": "+44 7700 900103", "type": "Corporate", "preferred_vehicle": "Mercedes V-Class", "notes": "Requires invoicing, PO number.",          "last_contact": "2026-09-16"},
    {"id": 4,  "name": "Emma Thompson",       "email": "emma.thompson@example.com",    "phone": "+44 7700 900104", "type": "Leisure",   "preferred_vehicle": "Mercedes S-Class", "notes": "Anniversary trip to Loch Lomond.",        "last_contact": "2026-09-14"},
    {"id": 5,  "name": "Oliver Grant",        "email": "oliver.grant@example.com",     "phone": "+44 7700 900105", "type": "Golf",      "preferred_vehicle": "Mercedes V-Class", "notes": "Golf trip to St Andrews, 4 bags.",        "last_contact": "2026-09-16"},
    {"id": 6,  "name": "Priya Sharma",        "email": "priya.sharma@example.com",     "phone": "+44 7700 900106", "type": "Wedding",   "preferred_vehicle": "Mercedes S-Class", "notes": "Wedding 22 Sep, bride's parents.",        "last_contact": "2026-09-12"},
    {"id": 7,  "name": "Robert Fraser",       "email": "robert.fraser@example.com",    "phone": "+44 7700 900107", "type": "Corporate", "preferred_vehicle": "Mercedes E-Class", "notes": "Frequent flyer, Glasgow ↔ Edinburgh.",    "last_contact": "2026-09-17"},
    {"id": 8,  "name": "Aisha Khan",          "email": "aisha.khan@example.com",       "phone": "+44 7700 900108", "type": "Leisure",   "preferred_vehicle": "Mercedes E-Class", "notes": "Family of 4, needs child seats.",         "last_contact": "2026-09-13"},
    {"id": 9,  "name": "Michael O'Brien",     "email": "michael.obrien@example.com",   "phone": "+44 7700 900109", "type": "Airport",   "preferred_vehicle": "Mercedes S-Class", "notes": "Monthly London trips.",                   "last_contact": "2026-09-15"},
    {"id": 10, "name": "Chloe Anderson",      "email": "chloe.anderson@example.com",   "phone": "+44 7700 900110", "type": "Leisure",   "preferred_vehicle": "Mercedes V-Class", "notes": "Hen party, 6 passengers.",                "last_contact": "2026-09-11"},
    {"id": 11, "name": "David Murray",        "email": "david.murray@example.com",     "phone": "+44 7700 900111", "type": "Golf",      "preferred_vehicle": "Mercedes V-Class", "notes": "Gleneagles regular, 4 golfers.",          "last_contact": "2026-09-14"},
    {"id": 12, "name": "Sophie Turner",       "email": "sophie.turner@example.com",    "phone": "+44 7700 900112", "type": "Corporate", "preferred_vehicle": "Mercedes E-Class", "notes": "Legal firm, confidential travel.",        "last_contact": "2026-09-16"},
    {"id": 13, "name": "Liam Patterson",      "email": "liam.patterson@example.com",   "phone": "+44 7700 900113", "type": "Airport",   "preferred_vehicle": "Mercedes S-Class", "notes": "Early morning flights, 04:30 pickups.",   "last_contact": "2026-09-17"},
    {"id": 14, "name": "Hannah Reid",         "email": "hannah.reid@example.com",      "phone": "+44 7700 900114", "type": "Wedding",   "preferred_vehicle": "Mercedes S-Class", "notes": "Wedding 25 Sep, 2 vehicles required.",    "last_contact": "2026-09-10"},
    {"id": 15, "name": "Callum Stewart",      "email": "callum.stewart@example.com",   "phone": "+44 7700 900115", "type": "Leisure",   "preferred_vehicle": "Mercedes E-Class", "notes": "Concert at Hydro, drop-off only.",        "last_contact": "2026-09-16"},
]

# ---------------------------------------------------------------------------
# DRIVERS (6)
# ---------------------------------------------------------------------------
DRIVERS = [
    {"id": 1, "name": "Brian Stewart",   "status": "Available", "vehicle": "Mercedes S-Class", "phone": "+44 7700 800101", "today_trips": 3, "next_pickup": "14:30", "assignment": "GLT-1052", "rating": 4.9},
    {"id": 2, "name": "David Campbell",  "status": "On Trip",   "vehicle": "Mercedes E-Class", "phone": "+44 7700 800102", "today_trips": 4, "next_pickup": "18:15", "assignment": "GLT-1055", "rating": 4.8},
    {"id": 3, "name": "Sharon McDonald", "status": "Available", "vehicle": "Mercedes V-Class", "phone": "+44 7700 800103", "today_trips": 2, "next_pickup": "11:00", "assignment": "GLT-1049", "rating": 5.0},
    {"id": 4, "name": "Alan Ferguson",   "status": "Assigned",  "vehicle": "Mercedes S-Class", "phone": "+44 7700 800104", "today_trips": 2, "next_pickup": "16:45", "assignment": "GLT-1057", "rating": 4.9},
    {"id": 5, "name": "Marie Docherty",  "status": "Available", "vehicle": "Mercedes E-Class", "phone": "+44 7700 800105", "today_trips": 1, "next_pickup": "19:30", "assignment": "—",        "rating": 4.7},
    {"id": 6, "name": "Peter Wallace",   "status": "Off Duty",  "vehicle": "Mercedes V-Class", "phone": "+44 7700 800106", "today_trips": 0, "next_pickup": "—",     "assignment": "—",        "rating": 4.8},
]

# ---------------------------------------------------------------------------
# VEHICLES (3)
# ---------------------------------------------------------------------------
VEHICLES = [
    {"id": 1, "name": "Mercedes E-Class", "class": "Business",   "passengers": 3, "luggage": 2, "reg": "SF26 GLT", "availability": "Available", "driver": "David Campbell",  "status": "In Service"},
    {"id": 2, "name": "Mercedes S-Class", "class": "Executive",  "passengers": 3, "luggage": 2, "reg": "SF26 GLU", "availability": "Available", "driver": "Brian Stewart",   "status": "In Service"},
    {"id": 3, "name": "Mercedes V-Class", "class": "First Class","passengers": 7, "luggage": 6, "reg": "SF26 GLV", "availability": "On Trip",   "driver": "Sharon McDonald", "status": "Service Due"},
]

# ---------------------------------------------------------------------------
# ENQUIRIES (15)
# ---------------------------------------------------------------------------
ENQUIRIES = [
    {"id": 1,  "customer": "Oliver Grant",        "pickup": "Glasgow Airport",       "destination": "St Andrews",          "date": "2026-09-18", "passengers": 4, "service": "Airport Transfer", "status": "Quote Required", "value": 540, "received": "2026-09-16"},
    {"id": 2,  "customer": "Priya Sharma",        "pickup": "Glasgow City Centre",   "destination": "Loch Lomond",         "date": "2026-09-22", "passengers": 2, "service": "Wedding",          "status": "Quote Sent",     "value": 620, "received": "2026-09-14"},
    {"id": 3,  "customer": "Robert Fraser",       "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre", "date": "2026-09-19", "passengers": 1, "service": "Corporate Travel", "status": "Quote Sent",     "value": 380, "received": "2026-09-15"},
    {"id": 4,  "customer": "Aisha Khan",          "pickup": "Glasgow Airport",       "destination": "Ayr",                 "date": "2026-09-20", "passengers": 4, "service": "Airport Transfer", "status": "New",            "value": 295, "received": "2026-09-17"},
    {"id": 5,  "customer": "Michael O'Brien",     "pickup": "Glasgow City Centre",   "destination": "Glasgow Airport",     "date": "2026-09-21", "passengers": 2, "service": "Airport Transfer", "status": "Converted",      "value": 180, "received": "2026-09-13"},
    {"id": 6,  "customer": "Chloe Anderson",      "pickup": "Glasgow City Centre",   "destination": "Turnberry",           "date": "2026-09-24", "passengers": 6, "service": "Concert/Event",    "status": "Quote Required", "value": 480, "received": "2026-09-16"},
    {"id": 7,  "customer": "David Murray",        "pickup": "Gleneagles Hotel",      "destination": "Glasgow Airport",     "date": "2026-09-23", "passengers": 4, "service": "Golf Trip",        "status": "Quote Sent",     "value": 420, "received": "2026-09-14"},
    {"id": 8,  "customer": "Sophie Turner",       "pickup": "Glasgow City Centre",   "destination": "Edinburgh City Centre","date": "2026-09-20", "passengers": 1, "service": "Corporate Travel", "status": "New",            "value": 340, "received": "2026-09-17"},
    {"id": 9,  "customer": "Liam Patterson",      "pickup": "Glasgow Airport",       "destination": "Perth",               "date": "2026-09-25", "passengers": 2, "service": "Airport Transfer", "status": "Quote Required", "value": 365, "received": "2026-09-16"},
    {"id": 10, "customer": "Hannah Reid",         "pickup": "Glasgow City Centre",   "destination": "Cameron House",       "date": "2026-09-25", "passengers": 4, "service": "Wedding",          "status": "Quote Sent",     "value": 720, "received": "2026-09-12"},
    {"id": 11, "customer": "Callum Stewart",      "pickup": "Glasgow City Centre",   "destination": "OVO Hydro",           "date": "2026-09-26", "passengers": 2, "service": "Concert/Event",    "status": "New",            "value": 95,  "received": "2026-09-17"},
    {"id": 12, "customer": "Emma Thompson",       "pickup": "Glasgow City Centre",   "destination": "Loch Lomond",         "date": "2026-09-19", "passengers": 2, "service": "City Transfer",    "status": "Converted",      "value": 380, "received": "2026-09-13"},
    {"id": 13, "customer": "Northstar Consulting","pickup": "Glasgow City Centre",   "destination": "Edinburgh City Centre","date": "2026-09-18", "passengers": 3, "service": "Corporate Travel", "status": "Converted",      "value": 340, "received": "2026-09-11"},
    {"id": 14, "customer": "Sarah Mitchell",      "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre", "date": "2026-09-18", "passengers": 1, "service": "Airport Transfer", "status": "Converted",      "value": 380, "received": "2026-09-10"},
    {"id": 15, "customer": "James Wilson",        "pickup": "Glasgow Airport",       "destination": "Gleneagles Hotel",    "date": "2026-09-18", "passengers": 3, "service": "Airport Transfer", "status": "Converted",      "value": 420, "received": "2026-09-08"},
]

# ---------------------------------------------------------------------------
# QUOTES (12)
# ---------------------------------------------------------------------------
QUOTES = [
    {"id": "Q-201", "customer": "Priya Sharma",        "journey": "Glasgow City Centre → Loch Lomond",         "value": 620, "date": "2026-09-22", "stage": "Awaiting Response", "days_since": 4, "sent": True},
    {"id": "Q-202", "customer": "Robert Fraser",       "journey": "Edinburgh Airport → Glasgow City Centre",   "value": 380, "date": "2026-09-19", "stage": "Awaiting Response", "days_since": 3, "sent": True},
    {"id": "Q-203", "customer": "David Murray",        "journey": "Gleneagles Hotel → Glasgow Airport",        "value": 420, "date": "2026-09-23", "stage": "Quote Sent",        "days_since": 4, "sent": True},
    {"id": "Q-204", "customer": "Hannah Reid",         "journey": "Glasgow City Centre → Cameron House",       "value": 720, "date": "2026-09-25", "stage": "Quote Sent",        "days_since": 6, "sent": True},
    {"id": "Q-205", "customer": "Oliver Grant",        "journey": "Glasgow Airport → St Andrews",              "value": 540, "date": "2026-09-18", "stage": "Quote Preparation",  "days_since": 2, "sent": False},
    {"id": "Q-206", "customer": "Chloe Anderson",      "journey": "Glasgow City Centre → Turnberry",           "value": 480, "date": "2026-09-24", "stage": "Quote Preparation",  "days_since": 1, "sent": False},
    {"id": "Q-207", "customer": "Liam Patterson",      "journey": "Glasgow Airport → Perth",                   "value": 365, "date": "2026-09-25", "stage": "New",               "days_since": 2, "sent": False},
    {"id": "Q-208", "customer": "Oliver Grant",        "journey": "Glasgow Airport → Gleneagles",              "value": 540, "date": "2026-09-18", "stage": "Awaiting Response", "days_since": 2, "sent": True},
    {"id": "Q-209", "customer": "Sophie Turner",       "journey": "Glasgow City Centre → Edinburgh City Centre","value": 340, "date": "2026-09-20", "stage": "New",               "days_since": 1, "sent": False},
    {"id": "Q-210", "customer": "Michael O'Brien",     "journey": "Glasgow City Centre → Glasgow Airport",     "value": 180, "date": "2026-09-21", "stage": "Confirmed",         "days_since": 5, "sent": True},
    {"id": "Q-211", "customer": "Emma Thompson",       "journey": "Glasgow City Centre → Loch Lomond",         "value": 380, "date": "2026-09-19", "stage": "Confirmed",         "days_since": 6, "sent": True},
    {"id": "Q-212", "customer": "Callum Stewart",      "journey": "Glasgow City Centre → OVO Hydro",           "value": 95,  "date": "2026-09-26", "stage": "Lost",              "days_since": 3, "sent": True},
]

# ---------------------------------------------------------------------------
# BOOKINGS (20)
# ---------------------------------------------------------------------------
BOOKINGS = [
    {"id": "GLT-1041", "customer": "James Wilson",        "pickup": "Glasgow Airport",       "destination": "Gleneagles Hotel",   "date": "2026-09-18", "time": "06:30", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 420, "status": "Confirmed",       "quote_id": "Q-208", "payment_status": "Paid"},
    {"id": "GLT-1042", "customer": "Sarah Mitchell",      "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre","date": "2026-09-18", "time": "09:15", "vehicle": "Mercedes E-Class", "driver": "David Campbell",  "value": 380, "status": "Confirmed",       "quote_id": "Q-202", "payment_status": "Balance Due"},
    {"id": "GLT-1043", "customer": "Northstar Consulting","pickup": "Glasgow City Centre",   "destination": "Edinburgh City Centre","date": "2026-09-18", "time": "11:00", "vehicle": "Mercedes V-Class", "driver": "Sharon McDonald", "value": 340, "status": "Driver Assigned", "quote_id": "Q-203", "payment_status": "Pending"},
    {"id": "GLT-1044", "customer": "Emma Thompson",       "pickup": "Glasgow City Centre",   "destination": "Loch Lomond",        "date": "2026-09-18", "time": "14:30", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 380, "status": "Pending",         "quote_id": "Q-211", "payment_status": "Pending"},
    {"id": "GLT-1045", "customer": "Priya Sharma",        "pickup": "Glasgow City Centre",   "destination": "Loch Lomond",        "date": "2026-09-18", "time": "16:00", "vehicle": "Mercedes S-Class", "driver": "Alan Ferguson",   "value": 620, "status": "Confirmed",       "quote_id": "Q-201", "payment_status": "Pending"},
    {"id": "GLT-1046", "customer": "Robert Fraser",       "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre","date": "2026-09-18", "time": "18:00", "vehicle": "Mercedes E-Class", "driver": "David Campbell",  "value": 380, "status": "Confirmed",       "quote_id": "Q-202", "payment_status": "Paid"},
    {"id": "GLT-1047", "customer": "Michael O'Brien",     "pickup": "Glasgow City Centre",   "destination": "Glasgow Airport",    "date": "2026-09-18", "time": "19:30", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 180, "status": "Confirmed",       "quote_id": "Q-210", "payment_status": "Paid"},
    {"id": "GLT-1048", "customer": "James Wilson",        "pickup": "Glasgow Airport",       "destination": "Gleneagles Hotel",   "date": "2026-09-18", "time": "06:30", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 420, "status": "Completed",       "quote_id": "Q-208", "payment_status": "Paid"},
    {"id": "GLT-1049", "customer": "Oliver Grant",        "pickup": "Glasgow Airport",       "destination": "St Andrews",         "date": "2026-09-18", "time": "08:00", "vehicle": "Mercedes V-Class", "driver": "Sharon McDonald", "value": 540, "status": "Confirmed",       "quote_id": "Q-205", "payment_status": "Pending"},
    {"id": "GLT-1050", "customer": "Aisha Khan",          "pickup": "Glasgow Airport",       "destination": "Ayr",                "date": "2026-09-19", "time": "10:00", "vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "value": 295, "status": "Confirmed",       "quote_id": None,    "payment_status": "Pending"},
    {"id": "GLT-1051", "customer": "David Murray",        "pickup": "Gleneagles Hotel",      "destination": "Glasgow Airport",    "date": "2026-09-20", "time": "07:30", "vehicle": "Mercedes V-Class", "driver": "Sharon McDonald", "value": 420, "status": "Confirmed",       "quote_id": "Q-203", "payment_status": "Pending"},
    {"id": "GLT-1052", "customer": "Hannah Reid",         "pickup": "Glasgow City Centre",   "destination": "Cameron House",      "date": "2026-09-20", "time": "13:00", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 720, "status": "Driver Assigned", "quote_id": "Q-204", "payment_status": "Balance Due"},
    {"id": "GLT-1053", "customer": "Sophie Turner",       "pickup": "Glasgow City Centre",   "destination": "Edinburgh City Centre","date": "2026-09-20", "time": "15:00", "vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "value": 340, "status": "Pending",         "quote_id": "Q-209", "payment_status": "Pending"},
    {"id": "GLT-1054", "customer": "Chloe Anderson",      "pickup": "Glasgow City Centre",   "destination": "Turnberry",          "date": "2026-09-21", "time": "12:00", "vehicle": "Mercedes V-Class", "driver": "Sharon McDonald", "value": 480, "status": "Confirmed",       "quote_id": "Q-206", "payment_status": "Pending"},
    {"id": "GLT-1055", "customer": "Liam Patterson",      "pickup": "Glasgow Airport",       "destination": "Perth",              "date": "2026-09-21", "time": "18:15", "vehicle": "Mercedes S-Class", "driver": "David Campbell",  "value": 365, "status": "Driver Assigned", "quote_id": "Q-207", "payment_status": "Pending"},
    {"id": "GLT-1056", "customer": "Callum Stewart",      "pickup": "Glasgow City Centre",   "destination": "OVO Hydro",          "date": "2026-09-22", "time": "19:00", "vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "value": 95,  "status": "Pending",         "quote_id": "Q-212", "payment_status": "Pending"},
    {"id": "GLT-1057", "customer": "Northstar Consulting","pickup": "Glasgow City Centre",   "destination": "Edinburgh City Centre","date": "2026-09-22", "time": "16:45", "vehicle": "Mercedes V-Class", "driver": "Alan Ferguson",   "value": 340, "status": "Driver Assigned", "quote_id": None,    "payment_status": "Pending"},
    {"id": "GLT-1058", "customer": "Priya Sharma",        "pickup": "Glasgow City Centre",   "destination": "Loch Lomond",        "date": "2026-09-25", "time": "10:30", "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "value": 620, "status": "Confirmed",       "quote_id": "Q-201", "payment_status": "Paid"},
    {"id": "GLT-1059", "customer": "Robert Fraser",       "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre","date": "2026-09-23", "time": "08:00", "vehicle": "Mercedes E-Class", "driver": "David Campbell",  "value": 380, "status": "Confirmed",       "quote_id": "Q-202", "payment_status": "Paid"},
    {"id": "GLT-1060", "customer": "Sarah Mitchell",      "pickup": "Edinburgh Airport",     "destination": "Glasgow City Centre","date": "2026-09-24", "time": "14:00", "vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "value": 380, "status": "Completed",       "quote_id": "Q-202", "payment_status": "Paid"},
]

# ---------------------------------------------------------------------------
# PAYMENTS (15)
# ---------------------------------------------------------------------------
PAYMENTS = [
    {"id": 1,  "booking_id": "GLT-1048", "customer": "James Wilson",        "invoice": "INV-1048", "amount": 420, "paid": 420, "balance": 0,   "status": "Paid",         "due_date": "2026-09-18"},
    {"id": 2,  "booking_id": "GLT-1042", "customer": "Sarah Mitchell",      "invoice": "INV-1042", "amount": 380, "paid": 200, "balance": 180, "status": "Balance Due",  "due_date": "2026-09-25"},
    {"id": 3,  "booking_id": "GLT-1041", "customer": "James Wilson",        "invoice": "INV-1041", "amount": 420, "paid": 420, "balance": 0,   "status": "Paid",         "due_date": "2026-09-18"},
    {"id": 4,  "booking_id": "GLT-1045", "customer": "Priya Sharma",        "invoice": "INV-1045", "amount": 620, "paid": 0,   "balance": 620, "status": "Overdue",      "due_date": "2026-09-16"},
    {"id": 5,  "booking_id": "GLT-1046", "customer": "Robert Fraser",       "invoice": "INV-1046", "amount": 380, "paid": 380, "balance": 0,   "status": "Paid",         "due_date": "2026-09-18"},
    {"id": 6,  "booking_id": "GLT-1047", "customer": "Michael O'Brien",     "invoice": "INV-1047", "amount": 180, "paid": 180, "balance": 0,   "status": "Paid",         "due_date": "2026-09-18"},
    {"id": 7,  "booking_id": "GLT-1049", "customer": "Oliver Grant",        "invoice": "INV-1049", "amount": 540, "paid": 0,   "balance": 540, "status": "Pending",      "due_date": "2026-09-25"},
    {"id": 8,  "booking_id": "GLT-1050", "customer": "Aisha Khan",          "invoice": "INV-1050", "amount": 295, "paid": 0,   "balance": 295, "status": "Pending",      "due_date": "2026-09-26"},
    {"id": 9,  "booking_id": "GLT-1051", "customer": "David Murray",        "invoice": "INV-1051", "amount": 420, "paid": 0,   "balance": 420, "status": "Pending",      "due_date": "2026-09-27"},
    {"id": 10, "booking_id": "GLT-1052", "customer": "Hannah Reid",         "invoice": "INV-1052", "amount": 720, "paid": 300, "balance": 420, "status": "Balance Due",  "due_date": "2026-09-27"},
    {"id": 11, "booking_id": "GLT-1053", "customer": "Sophie Turner",       "invoice": "INV-1053", "amount": 340, "paid": 0,   "balance": 340, "status": "Pending",      "due_date": "2026-09-27"},
    {"id": 12, "booking_id": "GLT-1054", "customer": "Chloe Anderson",      "invoice": "INV-1054", "amount": 480, "paid": 0,   "balance": 480, "status": "Pending",      "due_date": "2026-09-28"},
    {"id": 13, "booking_id": "GLT-1058", "customer": "Priya Sharma",        "invoice": "INV-1058", "amount": 620, "paid": 620, "balance": 0,   "status": "Paid",         "due_date": "2026-09-25"},
    {"id": 14, "booking_id": "GLT-1059", "customer": "Robert Fraser",       "invoice": "INV-1059", "amount": 380, "paid": 380, "balance": 0,   "status": "Paid",         "due_date": "2026-09-23"},
    {"id": 15, "booking_id": "GLT-1060", "customer": "Sarah Mitchell",      "invoice": "INV-1060", "amount": 380, "paid": 380, "balance": 0,   "status": "Paid",         "due_date": "2026-09-24"},
]

# ---------------------------------------------------------------------------
# FOLLOW-UPS (10)
# ---------------------------------------------------------------------------
FOLLOWUPS = [
    {"id": 1,  "quote_id": "Q-208", "customer": "Oliver Grant",   "value": 540, "sent_days_ago": 2, "status": "No response", "next_action": "Send follow-up", "channel": "Email"},
    {"id": 2,  "quote_id": "Q-201", "customer": "Priya Sharma",   "value": 620, "sent_days_ago": 4, "status": "No response", "next_action": "Send follow-up", "channel": "Email"},
    {"id": 3,  "quote_id": "Q-202", "customer": "Robert Fraser",  "value": 380, "sent_days_ago": 3, "status": "No response", "next_action": "Send follow-up", "channel": "Email"},
    {"id": 4,  "quote_id": "Q-203", "customer": "David Murray",   "value": 420, "sent_days_ago": 4, "status": "Reminder sent","next_action": "Call customer", "channel": "Phone"},
    {"id": 5,  "quote_id": "Q-204", "customer": "Hannah Reid",    "value": 720, "sent_days_ago": 6, "status": "No response", "next_action": "Send final follow-up", "channel": "Email"},
    {"id": 6,  "quote_id": "Q-205", "customer": "Oliver Grant",   "value": 540, "sent_days_ago": 0, "status": "Not sent",    "next_action": "Prepare quote",  "channel": "—"},
    {"id": 7,  "quote_id": "Q-206", "customer": "Chloe Anderson",  "value": 480, "sent_days_ago": 0, "status": "Not sent",    "next_action": "Prepare quote",  "channel": "—"},
    {"id": 8,  "quote_id": "Q-207", "customer": "Liam Patterson",  "value": 365, "sent_days_ago": 0, "status": "Not sent",    "next_action": "Prepare quote",  "channel": "—"},
    {"id": 9,  "quote_id": "Q-209", "customer": "Sophie Turner",   "value": 340, "sent_days_ago": 0, "status": "Not sent",    "next_action": "Prepare quote",  "channel": "—"},
    {"id": 10, "quote_id": "Q-212", "customer": "Callum Stewart",  "value": 95,  "sent_days_ago": 3, "status": "Lost",        "next_action": "Archive",       "channel": "Email"},
]

# ---------------------------------------------------------------------------
# AIRPORT TRANSFERS (10)
# ---------------------------------------------------------------------------
AIRPORT_TRANSFERS = [
    {"id": 1,  "type": "Arrival",   "flight": "BA147",  "airport": "Glasgow Airport",   "time": "18:35", "date": "2026-09-18", "passenger": "John Smith",    "passengers": 3, "pickup": "Glasgow Airport",     "destination": "Gleneagles Hotel",  "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "status": "Driver Assigned", "booking_id": "GLT-1041"},
    {"id": 2,  "type": "Arrival",   "flight": "BA1442", "airport": "Edinburgh Airport", "time": "09:15", "date": "2026-09-18", "passenger": "Sarah Mitchell", "passengers": 1, "pickup": "Edinburgh Airport",   "destination": "Glasgow City Centre","vehicle": "Mercedes E-Class", "driver": "David Campbell",  "status": "Driver Assigned", "booking_id": "GLT-1042"},
    {"id": 3,  "type": "Departure", "flight": "BA1455", "airport": "Glasgow Airport",   "time": "06:30", "date": "2026-09-18", "passenger": "James Wilson",   "passengers": 3, "pickup": "Gleneagles Hotel",    "destination": "Glasgow Airport",   "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "status": "Completed",       "booking_id": "GLT-1048"},
    {"id": 4,  "type": "Arrival",   "flight": "KL1287", "airport": "Edinburgh Airport", "time": "16:00", "date": "2026-09-18", "passenger": "Robert Fraser",  "passengers": 1, "pickup": "Edinburgh Airport",   "destination": "Glasgow City Centre","vehicle": "Mercedes E-Class", "driver": "David Campbell",  "status": "Confirmed",       "booking_id": "GLT-1046"},
    {"id": 5,  "type": "Departure", "flight": "BA1488", "airport": "Glasgow Airport",   "time": "19:30", "date": "2026-09-18", "passenger": "Michael O'Brien","passengers": 2, "pickup": "Glasgow City Centre", "destination": "Glasgow Airport",   "vehicle": "Mercedes S-Class", "driver": "Brian Stewart",   "status": "Confirmed",       "booking_id": "GLT-1047"},
    {"id": 6,  "type": "Arrival",   "flight": "AF1680", "airport": "Edinburgh Airport", "time": "19:30", "date": "2026-09-22", "passenger": "New Customer",   "passengers": 4, "pickup": "Edinburgh Airport",   "destination": "Gleneagles Hotel",  "vehicle": "Mercedes V-Class", "driver": "—",              "status": "Unassigned",      "booking_id": None},
    {"id": 7,  "type": "Arrival",   "flight": "LH974",  "airport": "Glasgow Airport",   "time": "08:00", "date": "2026-09-19", "passenger": "Aisha Khan",     "passengers": 4, "pickup": "Glasgow Airport",     "destination": "Ayr",               "vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "status": "Driver Assigned", "booking_id": "GLT-1050"},
    {"id": 8,  "type": "Departure", "flight": "BA1470", "airport": "Glasgow Airport",   "time": "07:30", "date": "2026-09-20", "passenger": "David Murray",   "passengers": 4, "pickup": "Gleneagles Hotel",    "destination": "Glasgow Airport",   "vehicle": "Mercedes V-Class", "driver": "Sharon McDonald", "status": "Confirmed",       "booking_id": "GLT-1051"},
    {"id": 9,  "type": "Arrival",   "flight": "EK25",   "airport": "Glasgow Airport",   "time": "18:15", "date": "2026-09-21", "passenger": "Liam Patterson", "passengers": 2, "pickup": "Glasgow Airport",     "destination": "Perth",             "vehicle": "Mercedes S-Class", "driver": "David Campbell",  "status": "Driver Assigned", "booking_id": "GLT-1055"},
    {"id": 10, "type": "Arrival",   "flight": "BA1499", "airport": "Edinburgh Airport", "time": "14:00", "date": "2026-09-24", "passenger": "Sarah Mitchell", "passengers": 1, "pickup": "Edinburgh Airport",   "destination": "Glasgow City Centre","vehicle": "Mercedes E-Class", "driver": "Marie Docherty",  "status": "Confirmed",       "booking_id": "GLT-1060"},
]

# ---------------------------------------------------------------------------
# REVENUE — LAST 7 DAYS (deterministic)
# ---------------------------------------------------------------------------
REVENUE_LAST_7_DAYS = {
    "2026-09-12": 3200,
    "2026-09-13": 4100,
    "2026-09-14": 2850,
    "2026-09-15": 5200,
    "2026-09-16": 4650,
    "2026-09-17": 3900,
    "2026-09-18": 4850,
}

# Bookings by service
BOOKINGS_BY_SERVICE = {
    "Airport Transfer": 7,
    "Corporate": 4,
    "Wedding": 2,
    "Golf": 3,
    "Events": 2,
    "Hotel Transfer": 2,
}