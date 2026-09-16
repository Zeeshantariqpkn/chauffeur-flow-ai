"""
Simulated notification helpers for ChauffeurFlow AI.
No real emails or messages are sent — all actions are demo simulations.
"""

import streamlit as st


def demo_success(message: str):
    st.success(f"✓ {message}")


def demo_info(message: str):
    st.info(f"● {message}")


def demo_warning(message: str):
    st.warning(f"⚠ {message}")


def demo_error(message: str):
    st.error(f"✕ {message}")


def notify_quote_sent(customer: str, quote_id: str, value: float):
    demo_success(f"Demo quote {quote_id} generated for {customer} — £{value:,.0f}")


def notify_followup_queued(customer: str):
    demo_success(f"Demo follow-up queued for {customer}")


def notify_driver(driver: str, booking_id: str):
    demo_success(f"Demo driver notification created for {driver} — booking {booking_id}")


def notify_booking_created(booking_id: str):
    demo_success(f"Demo booking {booking_id} created")


def notify_payment_recorded(booking_id: str, amount: float):
    demo_success(f"Demo payment of £{amount:,.2f} recorded for {booking_id}")


def notify_review_requested(customer: str):
    demo_success(f"Demo review request generated for {customer}")


def notify_assigned(driver: str, booking_id: str, vehicle: str):
    demo_success(f"Demo assignment: {driver} → {booking_id} ({vehicle})")