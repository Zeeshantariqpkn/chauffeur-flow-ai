"""
SQLite database layer for ChauffeurFlow AI.
Uses st.session_state for a lightweight cache that is easy to invalidate.
"""

import sqlite3
import os
import streamlit as st
from data import demo_data


DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "chauffeurflow.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(force_reset: bool = False):
    if force_reset and os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    first_run = not os.path.exists(DB_PATH)
    conn = get_connection()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT, phone TEXT, type TEXT, preferred_vehicle TEXT, notes TEXT, last_contact TEXT);
        CREATE TABLE IF NOT EXISTS enquiries (id INTEGER PRIMARY KEY, customer TEXT, pickup TEXT, destination TEXT, date TEXT, passengers INTEGER, service TEXT, status TEXT, value REAL, received TEXT);
        CREATE TABLE IF NOT EXISTS quotes (id TEXT PRIMARY KEY, customer TEXT, journey TEXT, value REAL, date TEXT, stage TEXT, days_since INTEGER, sent INTEGER);
        CREATE TABLE IF NOT EXISTS bookings (id TEXT PRIMARY KEY, customer TEXT, pickup TEXT, destination TEXT, date TEXT, time TEXT, vehicle TEXT, driver TEXT, value REAL, status TEXT, quote_id TEXT, payment_status TEXT);
        CREATE TABLE IF NOT EXISTS drivers (id INTEGER PRIMARY KEY, name TEXT, status TEXT, vehicle TEXT, phone TEXT, today_trips INTEGER, next_pickup TEXT, assignment TEXT, rating REAL);
        CREATE TABLE IF NOT EXISTS vehicles (id INTEGER PRIMARY KEY, name TEXT, class TEXT, passengers INTEGER, luggage INTEGER, reg TEXT, availability TEXT, driver TEXT, status TEXT);
        CREATE TABLE IF NOT EXISTS payments (id INTEGER PRIMARY KEY, booking_id TEXT, customer TEXT, invoice TEXT, amount REAL, paid REAL, balance REAL, status TEXT, due_date TEXT);
        CREATE TABLE IF NOT EXISTS followups (id INTEGER PRIMARY KEY, quote_id TEXT, customer TEXT, value REAL, sent_days_ago INTEGER, status TEXT, next_action TEXT, channel TEXT);
        CREATE TABLE IF NOT EXISTS airport_transfers (id INTEGER PRIMARY KEY, type TEXT, flight TEXT, airport TEXT, time TEXT, date TEXT, passenger TEXT, passengers INTEGER, pickup TEXT, destination TEXT, vehicle TEXT, driver TEXT, status TEXT, booking_id TEXT);
        """
    )

    if first_run:
        seed_demo_data(cur)
        conn.commit()

    conn.close()


def seed_demo_data(cur):
    for c in demo_data.CUSTOMERS:
        cur.execute("INSERT OR REPLACE INTO customers VALUES (?,?,?,?,?,?,?,?)",
                    (c["id"], c["name"], c["email"], c["phone"], c["type"], c["preferred_vehicle"], c["notes"], c["last_contact"]))
    for d in demo_data.DRIVERS:
        cur.execute("INSERT OR REPLACE INTO drivers VALUES (?,?,?,?,?,?,?,?,?)",
                    (d["id"], d["name"], d["status"], d["vehicle"], d["phone"], d["today_trips"], d["next_pickup"], d["assignment"], d["rating"]))
    for v in demo_data.VEHICLES:
        cur.execute("INSERT OR REPLACE INTO vehicles VALUES (?,?,?,?,?,?,?,?,?)",
                    (v["id"], v["name"], v["class"], v["passengers"], v["luggage"], v["reg"], v["availability"], v["driver"], v["status"]))
    for e in demo_data.ENQUIRIES:
        cur.execute("INSERT OR REPLACE INTO enquiries VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (e["id"], e["customer"], e["pickup"], e["destination"], e["date"], e["passengers"], e["service"], e["status"], e["value"], e["received"]))
    for q in demo_data.QUOTES:
        cur.execute("INSERT OR REPLACE INTO quotes VALUES (?,?,?,?,?,?,?,?)",
                    (q["id"], q["customer"], q["journey"], q["value"], q["date"], q["stage"], q["days_since"], 1 if q["sent"] else 0))
    for b in demo_data.BOOKINGS:
        cur.execute("INSERT OR REPLACE INTO bookings VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                    (b["id"], b["customer"], b["pickup"], b["destination"], b["date"], b["time"], b["vehicle"], b["driver"], b["value"], b["status"], b["quote_id"], b["payment_status"]))
    for p in demo_data.PAYMENTS:
        cur.execute("INSERT OR REPLACE INTO payments VALUES (?,?,?,?,?,?,?,?,?)",
                    (p["id"], p["booking_id"], p["customer"], p["invoice"], p["amount"], p["paid"], p["balance"], p["status"], p["due_date"]))
    for f in demo_data.FOLLOWUPS:
        cur.execute("INSERT OR REPLACE INTO followups VALUES (?,?,?,?,?,?,?,?)",
                    (f["id"], f["quote_id"], f["customer"], f["value"], f["sent_days_ago"], f["status"], f["next_action"], f["channel"]))
    for a in demo_data.AIRPORT_TRANSFERS:
        cur.execute("INSERT OR REPLACE INTO airport_transfers VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (a["id"], a["type"], a["flight"], a["airport"], a["time"], a["date"], a["passenger"], a["passengers"], a["pickup"], a["destination"], a["vehicle"], a["driver"], a["status"], a["booking_id"]))


# ---------------------------------------------------------------------------
# Query helpers (no caching — fast enough for demo, always fresh)
# ---------------------------------------------------------------------------

def _rows_to_dicts(rows):
    return [dict(r) for r in rows]


def get_customers():
    conn = get_connection(); rows = conn.execute("SELECT * FROM customers ORDER BY name").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_bookings():
    conn = get_connection(); rows = conn.execute("SELECT * FROM bookings ORDER BY date, time").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_quotes():
    conn = get_connection(); rows = conn.execute("SELECT * FROM quotes").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_drivers():
    conn = get_connection(); rows = conn.execute("SELECT * FROM drivers").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_vehicles():
    conn = get_connection(); rows = conn.execute("SELECT * FROM vehicles").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_enquiries():
    conn = get_connection(); rows = conn.execute("SELECT * FROM enquiries ORDER BY id").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_payments():
    conn = get_connection(); rows = conn.execute("SELECT * FROM payments ORDER BY id").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_followups():
    conn = get_connection(); rows = conn.execute("SELECT * FROM followups ORDER BY id").fetchall(); conn.close()
    return _rows_to_dicts(rows)


def get_airport_transfers():
    conn = get_connection(); rows = conn.execute("SELECT * FROM airport_transfers ORDER BY date, time").fetchall(); conn.close()
    return _rows_to_dicts(rows)


# ---------------------------------------------------------------------------
# Mutations
# ---------------------------------------------------------------------------

def update_booking_status(booking_id: str, new_status: str):
    conn = get_connection(); conn.execute("UPDATE bookings SET status=? WHERE id=?", (new_status, booking_id)); conn.commit(); conn.close()


def assign_driver(booking_id: str, driver_name: str, vehicle_name: str):
    conn = get_connection()
    conn.execute("UPDATE bookings SET driver=?, vehicle=?, status=? WHERE id=?",
                 (driver_name, vehicle_name, "Driver Assigned", booking_id))
    conn.commit(); conn.close()


def update_quote_stage(quote_id: str, stage: str):
    conn = get_connection(); conn.execute("UPDATE quotes SET stage=? WHERE id=?", (stage, quote_id)); conn.commit(); conn.close()


def create_enquiry(customer, pickup, destination, date, passengers, service, status, value, received):
    conn = get_connection()
    conn.execute("INSERT INTO enquiries (customer,pickup,destination,date,passengers,service,status,value,received) VALUES (?,?,?,?,?,?,?,?,?)",
                 (customer, pickup, destination, date, passengers, service, status, value, received))
    conn.commit(); conn.close()


def update_payment(booking_id: str, amount_paid: float):
    conn = get_connection()
    row = conn.execute("SELECT amount, paid FROM payments WHERE booking_id=?", (booking_id,)).fetchone()
    if row:
        new_paid = row["paid"] + amount_paid
        new_balance = max(row["amount"] - new_paid, 0)
        new_status = "Paid" if new_balance <= 0 else "Balance Due"
        conn.execute("UPDATE payments SET paid=?, balance=?, status=? WHERE booking_id=?",
                     (new_paid, new_balance, new_status, booking_id))
        conn.execute("UPDATE bookings SET payment_status=? WHERE id=?", (new_status, booking_id))
    conn.commit(); conn.close()