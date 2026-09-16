"""
ChauffeurFlow AI — AI-Powered Chauffeur Operations
GLT Demo Environment

A premium sales demonstration platform for Glasgow Luxury Transfer Ltd.
All data is fictional. Not an official GLT system.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

from data import demo_data
from utils import database, calculations, ai, notifications

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="ChauffeurFlow AI",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Database init (once)
# ---------------------------------------------------------------------------
database.init_db()

# ---------------------------------------------------------------------------
# Custom CSS — premium light SaaS aesthetic
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    /* Global */
    html, body, [class*="css"] {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        color: #0f172a;
    }
    .stApp { background: #ffffff; }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container { padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1400px; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #f8fafc;
        border-right: 1px solid #e2e8f0;
    }
    section[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }

    /* Headings */
    h1, h2, h3, h4 { color: #0f172a; font-weight: 700; letter-spacing: -0.01em; }
    h1 { font-size: 1.9rem; }
    h2 { font-size: 1.3rem; margin-top: 0.5rem; }
    h3 { font-size: 1.05rem; }

    /* KPI cards */
    .kpi-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 18px 20px;
        box-shadow: 0 1px 2px rgba(15,23,42,0.03);
        transition: box-shadow 0.15s ease;
        height: 100%;
    }
    .kpi-card:hover { box-shadow: 0 4px 12px rgba(15,23,42,0.06); }
    .kpi-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748b;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .kpi-value {
        font-size: 1.9rem;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.1;
    }
    .kpi-sub {
        font-size: 0.8rem;
        color: #64748b;
        margin-top: 4px;
    }

    /* Section cards */
    .section-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 20px 22px;
        margin-bottom: 16px;
    }
    .section-title {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: #475569;
        font-weight: 700;
        margin-bottom: 12px;
    }

    /* Status pills */
    .pill {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }
    .pill-green  { background:#dcfce7; color:#166534; }
    .pill-blue   { background:#dbeafe; color:#1e40af; }
    .pill-amber  { background:#fef3c7; color:#92400e; }
    .pill-red    { background:#fee2e2; color:#991b1b; }
    .pill-grey   { background:#f1f5f9; color:#475569; }
    .pill-purple { background:#ede9fe; color:#5b21b6; }

    /* Alert card */
    .alert-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 3px solid #3b82f6;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 10px;
        transition: background 0.15s ease;
    }
    .alert-card:hover { background: #f8fafc; }
    .alert-card.amber { border-left-color: #f59e0b; }
    .alert-card.red   { border-left-color: #ef4444; }
    .alert-title { font-weight: 600; font-size: 0.9rem; color:#0f172a; }
    .alert-sub   { font-size: 0.8rem; color:#64748b; margin-top: 2px; }

    /* Pipeline stage */
    .pipeline-stage {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 10px;
    }
    .pipeline-count {
        font-size: 1.5rem;
        font-weight: 700;
        color: #0f172a;
    }

    /* Workflow steps */
    .workflow-step {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 8px;
        font-size: 0.78rem;
        font-weight: 600;
        margin: 2px 0;
        background: #f1f5f9;
        color: #64748b;
    }
    .workflow-step.active {
        background: #3b82f6;
        color: white;
    }
    .workflow-arrow { color:#cbd5e1; font-weight: 700; margin: 0 6px; }

    /* Kanban */
    .kanban-col {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 12px;
        min-height: 200px;
    }
    .kanban-title {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 700;
        color:#475569;
        margin-bottom: 10px;
    }
    .kanban-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 10px;
        margin-bottom: 8px;
        font-size: 0.82rem;
    }

    /* Driver card */
    .driver-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 14px;
        transition: box-shadow 0.15s ease;
    }
    .driver-card:hover { box-shadow: 0 4px 14px rgba(15,23,42,0.07); }

    /* Quote card */
    .quote-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 26px 30px;
        box-shadow: 0 2px 8px rgba(15,23,42,0.04);
    }
    .quote-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #e2e8f0;
        padding-bottom: 14px;
        margin-bottom: 18px;
    }
    .quote-brand { font-size: 1.15rem; font-weight: 700; color:#0f172a; }
    .quote-brand-sub { font-size: 0.72rem; color:#64748b; letter-spacing: 0.06em; text-transform: uppercase; }
    .quote-row { display:flex; justify-content:space-between; padding: 7px 0; border-bottom: 1px dashed #f1f5f9; font-size: 0.9rem; }
    .quote-row-label { color:#64748b; }
    .quote-row-value { color:#0f172a; font-weight: 600; }
    .quote-total { font-size: 1.6rem; font-weight: 700; color:#1e40af; text-align:right; }

    /* Buttons */
    .stButton > button {
        border-radius: 9px;
        font-weight: 600;
        border: 1px solid #e2e8f0;
        padding: 0.45rem 1rem;
        transition: all 0.15s ease;
    }
    .stButton > button[kind="primary"] {
        background: #1e40af;
        border-color: #1e40af;
        color: white;
    }
    .stButton > button[kind="primary"]:hover {
        background: #1d4ed8;
        border-color: #1d4ed8;
    }

    /* Tables */
    .dataframe { font-size: 0.86rem !important; }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 4px; border-bottom: 1px solid #e2e8f0; }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        padding: 0 16px;
        font-weight: 600;
        color: #64748b;
    }
    .stTabs [aria-selected="true"] { color: #1e40af !important; }

    /* Divider */
    hr { border-color: #f1f5f9; }

    /* Empty state */
    .empty-state {
        text-align:center;
        padding: 40px 20px;
        color:#64748b;
        border: 1px dashed #e2e8f0;
        border-radius: 12px;
        background: #f8fafc;
    }
    .empty-title { font-weight: 600; color:#475569; font-size: 1rem; margin-bottom: 4px; }
    .empty-sub { font-size: 0.85rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pill(text: str, kind: str = "grey") -> str:
    return f'<span class="pill pill-{kind}">{text}</span>'


def status_pill(status: str) -> str:
    mapping = {
        "Confirmed": "green",
        "Completed": "green",
        "Paid": "green",
        "Driver Assigned": "blue",
        "Quote Sent": "blue",
        "Quote Required": "amber",
        "Pending": "amber",
        "Balance Due": "amber",
        "Awaiting Response": "amber",
        "New": "grey",
        "Lost": "red",
        "Overdue": "red",
        "Cancelled": "red",
        "On Trip": "blue",
        "Available": "green",
        "Assigned": "blue",
        "Off Duty": "grey",
        "Converted": "green",
        "Unassigned": "red",
    }
    return pill(status, mapping.get(status, "grey"))


def kpi_card(label: str, value: str, sub: str = ""):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_title(title: str):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def empty_state(title: str, subtitle: str):
    st.markdown(
        f"""
        <div class="empty-state">
            <div class="empty-title">{title}</div>
            <div class="empty-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0 4px 16px 4px;">
            <div style="font-size:1.05rem; font-weight:800; letter-spacing:0.04em; color:#0f172a;">
                CHAUFFEURFLOW AI
            </div>
            <div style="font-size:0.75rem; color:#64748b; margin-top:2px;">
                AI-Powered Chauffeur Operations
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:1px; background:#e2e8f0; margin-bottom:14px;"></div>', unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Enquiries",
            "Quotes",
            "Bookings",
            "Drivers",
            "Vehicles",
            "Customers",
            "Airport Transfers",
            "Payments",
            "Follow-ups",
            "AI Assistant",
        ],
        label_visibility="collapsed",
    )

    st.markdown('<div style="height:1px; background:#e2e8f0; margin: 18px 0 12px 0;"></div>', unsafe_allow_html=True)

    st.markdown(
        """
        <div style="padding: 10px 12px; background:#ffffff; border:1px solid #e2e8f0; border-radius:10px;">
            <div style="font-size:0.68rem; letter-spacing:0.1em; color:#1e40af; font-weight:700;">DEMO MODE</div>
            <div style="font-size:0.75rem; color:#64748b; margin-top:4px;">
                All data is fictional.<br>Built for luxury chauffeur operations.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Reset Demo Data", use_container_width=True):
        database.init_db(force_reset=True)
        st.cache_data.clear()
        notifications.demo_success("Demo database reset to original state.")
        st.rerun()


# ---------------------------------------------------------------------------
# Page: Overview
# ---------------------------------------------------------------------------
def page_overview():
    st.markdown("# Good morning, Operations Team")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Today\'s chauffeur operations at a glance.</div>',
        unsafe_allow_html=True,
    )

    bookings = database.get_bookings()
    today_bookings = [b for b in bookings if b["date"] == "2026-09-18"]
    confirmed = [b for b in today_bookings if b["status"] in ("Confirmed", "Driver Assigned", "Completed")]
    pending = [b for b in today_bookings if b["status"] == "Pending"]
    revenue_today = sum(b["value"] for b in today_bookings if b["status"] != "Cancelled")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi_card("Today's Bookings", str(len(today_bookings)), "Scheduled for 18 Sep")
    with c2:
        kpi_card("Confirmed", str(len(confirmed)), "Ready to dispatch")
    with c3:
        kpi_card("Pending", str(len(pending)), "Awaiting confirmation")
    with c4:
        kpi_card("Today's Revenue", f"£{revenue_today:,.0f}", "Confirmed & completed")

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # Today's operations
    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        section_title("Today's Chauffeur Operations")
        if today_bookings:
            df = pd.DataFrame(today_bookings)
            df = df.sort_values("time")
            display = df[["time", "customer", "pickup", "destination", "vehicle", "driver", "status"]].copy()
            display.columns = ["Time", "Passenger", "Pickup", "Destination", "Vehicle", "Driver", "Status"]
            display["Journey"] = display["Pickup"] + " → " + display["Destination"]
            display = display[["Time", "Passenger", "Journey", "Vehicle", "Driver", "Status"]]

            st.dataframe(
                display,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Status": st.column_config.TextColumn("Status"),
                },
            )
        else:
            empty_state("No bookings scheduled today", "New bookings will appear here.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    left, right = st.columns([1, 1])

    with left:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        section_title("Booking Pipeline")
        enquiries = database.get_enquiries()
        quotes = database.get_quotes()
        pipeline = {
            "New Enquiry": len([e for e in enquiries if e["status"] == "New"]),
            "Quote Sent": len([q for q in quotes if q["stage"] in ("Quote Sent", "Awaiting Response")]),
            "Confirmed": len([b for b in bookings if b["status"] in ("Confirmed", "Driver Assigned")]),
            "Completed": len([b for b in bookings if b["status"] == "Completed"]),
        }
        for stage, count in pipeline.items():
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:10px 12px; border-bottom:1px solid #f1f5f9;">
                    <div style="font-size:0.9rem; color:#334155; font-weight:500;">{stage}</div>
                    <div class="pipeline-count" style="font-size:1.2rem;">{count}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        section_title("Operational Alerts")
        alerts = [
            ("Flight arrival in 45 minutes", "BA147 — Driver not assigned", "amber"),
            ("Quote awaiting customer response", "£620 — Priya Sharma — 4 days", "amber"),
            ("Vehicle service due", "Mercedes V-Class — SF26 GLV", "red"),
            ("Payment overdue", "INV-1045 — Priya Sharma — £620", "red"),
        ]
        for title, sub, kind in alerts:
            st.markdown(
                f"""
                <div class="alert-card {kind}">
                    <div class="alert-title">{title}</div>
                    <div class="alert-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    # Charts
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        section_title("Revenue — Last 7 Days")
        rev = demo_data.REVENUE_LAST_7_DAYS
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x=list(rev.keys()),
                y=list(rev.values()),
                marker_color="#3b82f6",
                hovertemplate="£%{y:,.0f}<extra></extra>",
            )
        )
        fig.update_layout(
            height=280,
            margin=dict(l=10, r=10, t=10, b=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="#0f172a", size=11),
            yaxis=dict(gridcolor="#f1f5f9", tickprefix="£"),
            xaxis=dict(showgrid=False, tickangle=-30),
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        section_title("Bookings by Service")
        svc = demo_data.BOOKINGS_BY_SERVICE
        fig2 = go.Figure()
        fig2.add_trace(
            go.Pie(
                labels=list(svc.keys()),
                values=list(svc.values()),
                hole=0.55,
                marker=dict(colors=["#3b82f6", "#6366f1", "#8b5cf6", "#a855f7", "#ec4899", "#f59e0b"]),
                textinfo="label+percent",
                textfont=dict(size=11),
            )
        )
        fig2.update_layout(
            height=280,
            margin=dict(l=10, r=10, t=10, b=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="#0f172a", size=11),
            showlegend=False,
        )
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: Enquiries
# ---------------------------------------------------------------------------
def page_enquiries():
    st.markdown("# Customer Enquiries")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Capture, qualify and convert every transfer enquiry.</div>',
        unsafe_allow_html=True,
    )

    if "show_new_enquiry" not in st.session_state:
        st.session_state.show_new_enquiry = False

    col_btn, _ = st.columns([1, 5])
    with col_btn:
        if st.button("+ New Enquiry", type="primary"):
            st.session_state.show_new_enquiry = not st.session_state.show_new_enquiry

    if st.session_state.show_new_enquiry:
        with st.form("new_enquiry_form"):
            st.markdown("### New Enquiry")
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("Customer Name")
                email = st.text_input("Email")
                phone = st.text_input("Phone")
                pickup = st.text_input("Pickup Location")
                destination = st.text_input("Destination")
                travel_date = st.date_input("Travel Date")
            with c2:
                pickup_time = st.text_input("Pickup Time (e.g. 14:30)")
                passengers = st.number_input("Passengers", min_value=1, max_value=8, value=2)
                luggage = st.number_input("Luggage", min_value=0, max_value=8, value=1)
                service = st.selectbox(
                    "Service Type",
                    ["Airport Transfer", "Corporate Travel", "Wedding", "Golf Trip",
                     "Hotel Transfer", "Concert/Event", "City Transfer", "Custom Journey"],
                )
                vehicle = st.selectbox(
                    "Vehicle Preference",
                    ["Mercedes E-Class", "Mercedes S-Class", "Mercedes V-Class"],
                )
                return_journey = st.checkbox("Return Journey")
                notes = st.text_area("Special Requirements", height=80)

            submitted = st.form_submit_button("Generate Quote", type="primary")
            if submitted:
                if not name or not pickup or not destination:
                    notifications.demo_warning("Please complete name, pickup and destination.")
                else:
                    q = calculations.calculate_quote(
                        pickup, destination, vehicle, passengers, luggage, return_journey
                    )
                    st.session_state.parsed_enquiry = {
                        "customer": name, "email": email, "phone": phone,
                        "pickup": pickup, "destination": destination,
                        "date": str(travel_date), "time": pickup_time,
                        "passengers": passengers, "luggage": luggage,
                        "service": service, "vehicle": vehicle,
                        "return_journey": return_journey, "notes": notes,
                        "quote": q,
                    }
                    st.rerun()

    # Show generated quote preview
    if "parsed_enquiry" in st.session_state and st.session_state.parsed_enquiry:
        pe = st.session_state.parsed_enquiry
        q = pe["quote"]
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="quote-card">
                <div class="quote-header">
                    <div>
                        <div class="quote-brand">ChauffeurFlow AI — Quote Preview</div>
                        <div class="quote-brand-sub">GLT Demo Environment</div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:0.72rem; color:#64748b;">Quote Reference</div>
                        <div style="font-weight:700;">Q-DEMO-{datetime.now().strftime('%H%M%S')}</div>
                    </div>
                </div>
                <div class="quote-row"><div class="quote-row-label">Customer</div><div class="quote-row-value">{pe['customer']}</div></div>
                <div class="quote-row"><div class="quote-row-label">Journey</div><div class="quote-row-value">{pe['pickup']} → {pe['destination']}</div></div>
                <div class="quote-row"><div class="quote-row-label">Date</div><div class="quote-row-value">{calculations.format_date_uk(pe['date'])}</div></div>
                <div class="quote-row"><div class="quote-row-label">Passengers</div><div class="quote-row-value">{pe['passengers']}</div></div>
                <div class="quote-row"><div class="quote-row-label">Vehicle</div><div class="quote-row-value">{pe['vehicle']}</div></div>
                <div class="quote-row"><div class="quote-row-label">Estimated Distance</div><div class="quote-row-value">{q['distance_miles']} miles</div></div>
                <div style="margin-top:18px; text-align:right;">
                    <div style="font-size:0.72rem; color:#64748b; letter-spacing:0.08em;">DEMO ESTIMATED TOTAL</div>
                    <div class="quote-total">£{q['estimated_total']:.2f}</div>
                </div>
                <div style="margin-top:16px; padding:10px 12px; background:#fef3c7; border-radius:8px; font-size:0.78rem; color:#92400e;">
                    Demo pricing — replace with company's actual rate card. Not a real quotation.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        c1, c2, c3 = st.columns([1, 1, 4])
        with c1:
            if st.button("Send Quote", type="primary"):
                notifications.notify_quote_sent(pe["customer"], "Q-DEMO", q["estimated_total"])
        with c2:
            if st.button("Save Enquiry"):
                database.create_enquiry(
                    pe["customer"], pe["pickup"], pe["destination"], pe["date"],
                    pe["passengers"], pe["service"], "Quote Sent",
                    q["estimated_total"], str(demo_data.DEMO_TODAY.date()),
                )
                notifications.demo_success("Enquiry saved to demo database.")
                st.session_state.parsed_enquiry = None
                st.session_state.show_new_enquiry = False
                st.rerun()

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    # Filters
    enquiries = database.get_enquiries()
    all_statuses = ["All", "New", "Quote Required", "Quote Sent", "Converted", "Lost"]
    filter_choice = st.radio("Filter", all_statuses, horizontal=True, label_visibility="collapsed")

    if filter_choice != "All":
        filtered = [e for e in enquiries if e["status"] == filter_choice]
    else:
        filtered = enquiries

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    if not filtered:
        empty_state("No enquiries match this filter", "Try selecting a different status.")
    else:
        df = pd.DataFrame(filtered)
        df["date_display"] = df["date"].apply(calculations.format_date_uk)
        display = df[["customer", "pickup", "destination", "date_display", "passengers", "service", "status", "value"]].copy()
        display.columns = ["Customer", "Pickup", "Destination", "Date", "Passengers", "Service", "Status", "Est. Value"]
        display["Journey"] = display["Pickup"] + " → " + display["Destination"]
        display["Est. Value"] = display["Est. Value"].apply(lambda v: f"£{v:,.0f}")
        st.dataframe(
            display[["Customer", "Journey", "Date", "Passengers", "Service", "Status", "Est. Value"]],
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
        section_title("Open Enquiry Detail")
        enquiry_names = [f"{e['customer']} — {e['pickup']} → {e['destination']}" for e in filtered]
        selected = st.selectbox("Select enquiry", enquiry_names, label_visibility="collapsed")
        idx = enquiry_names.index(selected)
        e = filtered[idx]
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"**Customer**  \n{e['customer']}")
                st.markdown(f"**Service**  \n{e['service']}")
            with c2:
                st.markdown(f"**Journey**  \n{e['pickup']} → {e['destination']}")
                st.markdown(f"**Date**  \n{calculations.format_date_uk(e['date'])}")
            with c3:
                st.markdown(f"**Passengers**  \n{e['passengers']}")
                st.markdown(f"**Estimated Value**  \n£{e['value']:,.0f}")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            cta1, cta2, cta3 = st.columns([1, 1, 4])
            with cta1:
                if st.button("Generate Quote", key=f"genq_{e['id']}", type="primary"):
                    vehicle = "Mercedes V-Class" if e["passengers"] >= 4 else "Mercedes S-Class"
                    q = calculations.calculate_quote(e["pickup"], e["destination"], vehicle, e["passengers"])
                    st.session_state.parsed_enquiry = {
                        "customer": e["customer"], "email": "", "phone": "",
                        "pickup": e["pickup"], "destination": e["destination"],
                        "date": e["date"], "time": "",
                        "passengers": e["passengers"], "luggage": 1,
                        "service": e["service"], "vehicle": vehicle,
                        "return_journey": False, "notes": "",
                        "quote": q,
                    }
                    st.rerun()
            with cta2:
                if st.button("Convert to Booking", key=f"conv_{e['id']}"):
                    notifications.demo_success(f"Demo: {e['customer']} converted to booking.")
            st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: Quotes
# ---------------------------------------------------------------------------
def page_quotes():
    st.markdown("# Quote Pipeline")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Track every quotation from preparation to confirmation.</div>',
        unsafe_allow_html=True,
    )

    quotes = database.get_quotes()
    stages = ["New", "Quote Preparation", "Quote Sent", "Awaiting Response", "Confirmed", "Lost"]

    cols = st.columns(len(stages))
    for col, stage in zip(cols, stages):
        with col:
            stage_quotes = [q for q in quotes if q["stage"] == stage]
            st.markdown(
                f"""
                <div class="kanban-col">
                    <div class="kanban-title">{stage} <span style="color:#94a3b8;">({len(stage_quotes)})</span></div>
                    {''.join([
                        f'<div class="kanban-card"><div style="font-weight:600;">{q["customer"]}</div>'
                        f'<div style="color:#64748b; font-size:0.76rem; margin:4px 0;">{q["journey"]}</div>'
                        f'<div style="display:flex; justify-content:space-between; font-size:0.78rem;">'
                        f'<span style="font-weight:700; color:#1e40af;">£{q["value"]:,.0f}</span>'
                        f'<span style="color:#94a3b8;">{q["days_since"]}d</span></div></div>'
                        for q in stage_quotes
                    ]) or '<div style="color:#94a3b8; font-size:0.78rem; text-align:center; padding:16px;">No quotes</div>'}
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    section_title("Quote Detail")
    quote_labels = [f"{q['id']} — {q['customer']} — £{q['value']:,.0f}" for q in quotes]
    selected = st.selectbox("Select quote", quote_labels, label_visibility="collapsed")
    q = quotes[quote_labels.index(selected)]

    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"**Quote ID**  \n{q['id']}")
            st.markdown(f"**Customer**  \n{q['customer']}")
        with c2:
            st.markdown(f"**Journey**  \n{q['journey']}")
            st.markdown(f"**Date**  \n{calculations.format_date_uk(q['date'])}")
        with c3:
            st.markdown(f"**Value**  \n£{q['value']:,.0f}")
            st.markdown(f"**Stage**  \n{status_pill(q['stage'])}", unsafe_allow_html=True)

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
        new_stage = st.selectbox("Move to stage", stages, index=stages.index(q["stage"]) if q["stage"] in stages else 0)
        c1, c2, c3 = st.columns([1, 1, 4])
        with c1:
            if st.button("Update Stage", type="primary"):
                database.update_quote_stage(q["id"], new_stage)
                notifications.demo_success(f"Quote {q['id']} moved to {new_stage}.")
                st.rerun()
        with c2:
            if st.button("Send Follow-up"):
                notifications.notify_followup_queued(q["customer"])
        st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: Bookings
# ---------------------------------------------------------------------------
def page_bookings():
    st.markdown("# Booking Management")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Manage the full booking lifecycle from confirmation to completion.</div>',
        unsafe_allow_html=True,
    )

    bookings = database.get_bookings()

    filter_choice = st.radio(
        "Filter", ["Today", "Tomorrow", "This Week", "All"], horizontal=True, label_visibility="collapsed"
    )

    today = "2026-09-18"
    if filter_choice == "Today":
        filtered = [b for b in bookings if b["date"] == today]
    elif filter_choice == "Tomorrow":
        filtered = [b for b in bookings if b["date"] == "2026-09-19"]
    elif filter_choice == "This Week":
        filtered = [b for b in bookings if "2026-09-18" <= b["date"] <= "2026-09-24"]
    else:
        filtered = bookings

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    if not filtered:
        empty_state("No bookings in this range", "Try a different time filter.")
    else:
        df = pd.DataFrame(filtered)
        display = df[["id", "customer", "pickup", "destination", "date", "time", "vehicle", "driver", "value", "status"]].copy()
        display.columns = ["Booking ID", "Customer", "Pickup", "Destination", "Date", "Time", "Vehicle", "Driver", "Value", "Status"]
        display["Value"] = display["Value"].apply(lambda v: f"£{v:,.0f}")
        st.dataframe(display, use_container_width=True, hide_index=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    section_title("Booking Detail")

    booking_labels = [f"{b['id']} — {b['customer']} — {b['date']} {b['time']}" for b in filtered]
    if not booking_labels:
        return
    selected = st.selectbox("Select booking", booking_labels, label_visibility="collapsed")
    b = filtered[booking_labels.index(selected)]

    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown(f"### Booking {b['id']}")

        c1, c2, c3 = st.columns(3)
        with c1:
            section_title("Customer")
            st.markdown(f"**{b['customer']}**")
            cust = next((c for c in database.get_customers() if c["name"] == b["customer"]), None)
            if cust:
                st.markdown(f"{cust['phone']}")
                st.markdown(f"{cust['email']}")
        with c2:
            section_title("Journey")
            st.markdown(f"**{b['pickup']}**")
            st.markdown("→")
            st.markdown(f"**{b['destination']}**")
        with c3:
            section_title("Date & Time")
            st.markdown(f"**{calculations.format_date_uk(b['date'])}**")
            st.markdown(f"{b['time']}")

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"**Vehicle**  \n{b['vehicle']}")
        with c2:
            st.markdown(f"**Driver**  \n{b['driver']}")
        with c3:
            st.markdown(f"**Status**  \n{status_pill(b['status'])}", unsafe_allow_html=True)

        # Workflow
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        section_title("Workflow")
        steps = ["Enquiry", "Quote", "Confirmed", "Driver Assigned", "Pickup", "Completed"]
        status_to_step = {
            "Pending": 2,
            "Confirmed": 2,
            "Driver Assigned": 3,
            "Passenger Picked Up": 4,
            "Completed": 5,
            "Cancelled": 0,
        }
        current_step = status_to_step.get(b["status"], 0)
        html_steps = ""
        for i, step in enumerate(steps):
            active = "active" if i <= current_step else ""
            html_steps += f'<span class="workflow-step {active}">{step}</span>'
            if i < len(steps) - 1:
                html_steps += '<span class="workflow-arrow">→</span>'
        st.markdown(f'<div style="line-height:2.2;">{html_steps}</div>', unsafe_allow_html=True)

        # Actions
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        section_title("Actions")
        c1, c2, c3, c4 = st.columns(4)

        with c1:
            if b["driver"] == "—" or not b["driver"]:
                if st.button("Assign Driver", type="primary", key=f"assign_{b['id']}"):
                    available_drivers = [d for d in database.get_drivers() if d["status"] == "Available"]
                    if available_drivers:
                        chosen = available_drivers[0]
                        database.assign_driver(b["id"], chosen["name"], chosen["vehicle"])
                        notifications.notify_assigned(chosen["name"], b["id"], chosen["vehicle"])
                        st.rerun()
                    else:
                        notifications.demo_warning("No drivers currently available.")
            else:
                st.button("Driver Assigned", disabled=True, key=f"da_{b['id']}")

        with c2:
            if b["status"] in ("Confirmed", "Driver Assigned"):
                if st.button("Mark Picked Up", key=f"pick_{b['id']}"):
                    database.update_booking_status(b["id"], "Passenger Picked Up")
                    notifications.demo_success(f"Booking {b['id']} marked as picked up.")
                    st.rerun()

        with c3:
            if b["status"] in ("Passenger Picked Up", "Driver Assigned", "Confirmed"):
                if st.button("Mark Completed", key=f"comp_{b['id']}"):
                    database.update_booking_status(b["id"], "Completed")
                    notifications.demo_success(f"Booking {b['id']} completed. Payment updated, review request generated.")
                    st.rerun()

        with c4:
            if b["status"] != "Cancelled":
                if st.button("Cancel Booking", key=f"cancel_{b['id']}"):
                    database.update_booking_status(b["id"], "Cancelled")
                    notifications.demo_warning(f"Booking {b['id']} cancelled.")
                    st.rerun()

        # Review request for completed bookings
        if b["status"] == "Completed":
            st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:10px; padding:14px 16px;">
                    <div style="font-weight:600; color:#166534;">Trip Completed</div>
                    <div style="font-size:0.85rem; color:#166534; margin-top:4px;">
                        {b['customer']} — {b['pickup']} → {b['destination']} — £{b['value']:,.0f}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Generate Review Request", key=f"rev_{b['id']}"):
                msg = ai.generate_review_request(b["customer"], f"{b['pickup']} → {b['destination']}", b["value"])
                st.text_area("Review request message (DEMO)", msg, height=120, key=f"revmsg_{b['id']}")
                notifications.notify_review_requested(b["customer"])

        st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: Drivers
# ---------------------------------------------------------------------------
def page_drivers():
    st.markdown("# Driver Operations")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Manage driver availability, assignments and daily operations.</div>',
        unsafe_allow_html=True,
    )

    drivers = database.get_drivers()
    cols = st.columns(3)
    for i, d in enumerate(drivers):
        with cols[i % 3]:
            status_kind = {"Available": "green", "On Trip": "blue", "Assigned": "blue", "Off Duty": "grey"}.get(d["status"], "grey")
            st.markdown(
                f"""
                <div class="driver-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div style="font-weight:700; font-size:1.05rem;">{d['name']}</div>
                        {pill(d['status'], status_kind)}
                    </div>
                    <div style="font-size:0.82rem; color:#64748b; margin-top:6px;">{d['vehicle']}</div>
                    <div style="height:10px;"></div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem;">
                        <span style="color:#64748b;">Today's trips</span>
                        <span style="font-weight:600;">{d['today_trips']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Next pickup</span>
                        <span style="font-weight:600;">{d['next_pickup']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Assignment</span>
                        <span style="font-weight:600;">{d['assignment']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Rating</span>
                        <span style="font-weight:600;">{d['rating']} ★</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(f"Assign Driver — {d['name']}", key=f"drv_{d['id']}"):
                notifications.demo_success(f"Demo: {d['name']} assignment flow initiated.")


# ---------------------------------------------------------------------------
# Page: Vehicles
# ---------------------------------------------------------------------------
def page_vehicles():
    st.markdown("# Fleet Management")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Vehicle availability, capacity and service status.</div>',
        unsafe_allow_html=True,
    )

    vehicles = database.get_vehicles()
    df = pd.DataFrame(vehicles)
    display = df[["name", "class", "passengers", "luggage", "reg", "availability", "driver", "status"]].copy()
    display.columns = ["Vehicle", "Class", "Passengers", "Luggage", "Registration", "Availability", "Current Driver", "Status"]
    st.dataframe(display, use_container_width=True, hide_index=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    cols = st.columns(3)
    for i, v in enumerate(vehicles):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="driver-card">
                    <div style="font-weight:700; font-size:1.05rem;">{v['name']}</div>
                    <div style="font-size:0.78rem; color:#1e40af; font-weight:600; margin-top:2px;">{v['class']}</div>
                    <div style="height:10px;"></div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem;">
                        <span style="color:#64748b;">Passengers</span><span style="font-weight:600;">{v['passengers']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Luggage</span><span style="font-weight:600;">{v['luggage']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Registration</span><span style="font-weight:600;">{v['reg']}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Driver</span><span style="font-weight:600;">{v['driver']}</span>
                    </div>
                    <div style="margin-top:8px;">{status_pill(v['availability'])} {status_pill(v['status'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# Page: Customers
# ---------------------------------------------------------------------------
def page_customers():
    st.markdown("# Customers")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Customer profiles, history and lifetime value.</div>',
        unsafe_allow_html=True,
    )

    customers = database.get_customers()
    bookings = database.get_bookings()
    quotes = database.get_quotes()
    payments = database.get_payments()

    rows = []
    for c in customers:
        c_bookings = [b for b in bookings if b["customer"] == c["name"]]
        total_spend = sum(b["value"] for b in c_bookings if b["status"] != "Cancelled")
        last_journey = max((b["date"] for b in c_bookings), default="—")
        rows.append({
            "Customer": c["name"],
            "Bookings": len(c_bookings),
            "Last Journey": last_journey,
            "Total Spend": f"£{total_spend:,.0f}",
            "Preferred Vehicle": c["preferred_vehicle"],
            "Customer Type": c["type"],
            "Last Contact": c["last_contact"],
        })

    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    section_title("Customer Profile")

    names = [c["name"] for c in customers]
    selected = st.selectbox("Select customer", names, label_visibility="collapsed")
    c = next(x for x in customers if x["name"] == selected)

    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        c1, c2 = st.columns([1, 2])
        with c1:
            st.markdown(f"### {c['name']}")
            st.markdown(f"**Type:** {c['type']}")
            st.markdown(f"**Email:** {c['email']}")
            st.markdown(f"**Phone:** {c['phone']}")
            st.markdown(f"**Preferred vehicle:** {c['preferred_vehicle']}")
            st.markdown(f"**Notes:** {c['notes']}")
        with c2:
            c_bookings = [b for b in bookings if b["customer"] == c["name"]]
            section_title("Booking History")
            if c_bookings:
                bdf = pd.DataFrame(c_bookings)[["id", "date", "pickup", "destination", "value", "status"]]
                bdf.columns = ["ID", "Date", "Pickup", "Destination", "Value", "Status"]
                bdf["Value"] = bdf["Value"].apply(lambda v: f"£{v:,.0f}")
                st.dataframe(bdf, use_container_width=True, hide_index=True)
            else:
                empty_state("No bookings yet", "This customer has no booking history.")

            section_title("Quotes")
            c_quotes = [q for q in quotes if q["customer"] == c["name"]]
            if c_quotes:
                qdf = pd.DataFrame(c_quotes)[["id", "journey", "value", "stage"]]
                qdf.columns = ["Quote", "Journey", "Value", "Stage"]
                qdf["Value"] = qdf["Value"].apply(lambda v: f"£{v:,.0f}")
                st.dataframe(qdf, use_container_width=True, hide_index=True)
            else:
                st.caption("No quotes on record.")

            section_title("Payments")
            c_payments = [p for p in payments if p["customer"] == c["name"]]
            if c_payments:
                pdf = pd.DataFrame(c_payments)[["invoice", "amount", "paid", "balance", "status"]]
                pdf.columns = ["Invoice", "Amount", "Paid", "Balance", "Status"]
                for col in ["Amount", "Paid", "Balance"]:
                    pdf[col] = pdf[col].apply(lambda v: f"£{v:,.0f}")
                st.dataframe(pdf, use_container_width=True, hide_index=True)
            else:
                st.caption("No payment records.")

        st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: Airport Transfers
# ---------------------------------------------------------------------------
def page_airport_transfers():
    st.markdown("# Airport Transfer Operations")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Coordinate airport pickups with AI-assisted transfer checks. '
        '<em>Demo flight data.</em></div>',
        unsafe_allow_html=True,
    )

    transfers = database.get_airport_transfers()

    tab1, tab2 = st.tabs(["Glasgow Airport", "Edinburgh Airport"])
    with tab1:
        _render_airport_tab(transfers, "Glasgow Airport")
    with tab2:
        _render_airport_tab(transfers, "Edinburgh Airport")


def _render_airport_tab(transfers, airport):
    airport_transfers = [t for t in transfers if t["airport"] == airport]
    if not airport_transfers:
        empty_state("No transfers scheduled", f"No upcoming movements at {airport}.")
        return

    for t in airport_transfers:
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns([1, 1.2, 1.2, 1])
            with c1:
                st.markdown(f"**{t['type'].upper()}**")
                st.markdown(f"Flight: **{t['flight']}**")
                st.markdown(f"Time: **{t['time']}**")
                st.markdown(f"Date: {calculations.format_date_uk(t['date'])}")
            with c2:
                st.markdown(f"**Passenger**  \n{t['passenger']} ({t['passengers']} pax)")
                st.markdown(f"**Pickup**  \n{t['pickup']}")
            with c3:
                st.markdown(f"**Destination**  \n{t['destination']}")
                st.markdown(f"**Vehicle**  \n{t['vehicle']}")
            with c4:
                st.markdown(f"**Driver**  \n{t['driver']}")
                st.markdown(status_pill(t["status"]), unsafe_allow_html=True)

            # AI Transfer Check
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            section_title("AI Transfer Check")
            checks = [
                (t["status"] != "Unassigned", "Booking confirmed"),
                (t["driver"] != "—" and t["driver"], "Driver assigned"),
                (bool(t["vehicle"]), "Vehicle assigned"),
                (True, "Pickup instructions ready"),
            ]
            check_html = ""
            for ok, label in checks:
                icon = "✓" if ok else "⚠"
                color = "#166534" if ok else "#92400e"
                check_html += f'<div style="font-size:0.85rem; color:{color}; margin-bottom:3px;">{icon} {label}</div>'
            st.markdown(check_html, unsafe_allow_html=True)

            if not all(ok for ok, _ in checks):
                if st.button("Resolve Issue", key=f"resolve_{t['id']}", type="primary"):
                    notifications.demo_success("Demo: issue resolution workflow started.")
            st.markdown("</div>", unsafe_allow_html=True)

            # Timeline
            st.markdown(
                """
                <div style="display:flex; align-items:center; gap:10px; font-size:0.8rem; color:#64748b; margin: -6px 0 18px 0;">
                    <span>Flight Arrival</span><span style="color:#cbd5e1;">↓</span>
                    <span>Driver Monitoring</span><span style="color:#cbd5e1;">↓</span>
                    <span>Passenger Pickup</span><span style="color:#cbd5e1;">↓</span>
                    <span>Destination</span><span style="color:#cbd5e1;">↓</span>
                    <span>Trip Complete</span>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# Page: Payments
# ---------------------------------------------------------------------------
def page_payments():
    st.markdown("# Payment Tracking")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Invoice and payment status across all bookings.</div>',
        unsafe_allow_html=True,
    )

    payments = database.get_payments()
    total = sum(p["amount"] for p in payments)
    paid = sum(p["paid"] for p in payments)
    pending = sum(p["balance"] for p in payments if p["status"] == "Pending")
    overdue = sum(p["balance"] for p in payments if p["status"] == "Overdue")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi_card("Total Revenue", f"£{total:,.0f}", f"{len(payments)} invoices")
    with c2:
        kpi_card("Paid", f"£{paid:,.0f}", "Settled")
    with c3:
        kpi_card("Pending", f"£{pending:,.0f}", "Awaiting payment")
    with c4:
        kpi_card("Overdue", f"£{overdue:,.0f}", "Action required")

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    df = pd.DataFrame(payments)
    display = df[["booking_id", "customer", "invoice", "amount", "paid", "balance", "status"]].copy()
    display.columns = ["Booking", "Customer", "Invoice", "Amount", "Paid", "Balance", "Status"]
    for col in ["Amount", "Paid", "Balance"]:
        display[col] = display[col].apply(lambda v: f"£{v:,.0f}")
    st.dataframe(display, use_container_width=True, hide_index=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    section_title("Record Payment")
    booking_ids = [p["booking_id"] for p in payments if p["balance"] > 0]
    if booking_ids:
        selected = st.selectbox("Select booking", booking_ids, label_visibility="collapsed")
        amount = st.number_input("Amount to record (£)", min_value=1.0, value=100.0, step=10.0)
        if st.button("Record Payment", type="primary"):
            database.update_payment(selected, amount)
            notifications.notify_payment_recorded(selected, amount)
            st.rerun()
    else:
        empty_state("No outstanding balances", "All invoices are fully settled.")


# ---------------------------------------------------------------------------
# Page: Follow-ups
# ---------------------------------------------------------------------------
def page_followups():
    st.markdown("# Follow-up Automation")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Automated follow-up sequences that convert quotes into bookings.</div>',
        unsafe_allow_html=True,
    )

    followups = database.get_followups()

    # Automated journey visual
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    section_title("Automated Customer Journey")
    steps = ["Enquiry", "Quote Sent", "24h Reminder", "48h Follow-up", "Booking", "Trip Reminder", "Trip Completed", "Review Request"]
    html = ""
    for i, s in enumerate(steps):
        active = "active" if i in (0, 1, 2) else ""
        html += f'<span class="workflow-step {active}" style="margin-right:4px;">{s}</span>'
        if i < len(steps) - 1:
            html += '<span class="workflow-arrow">→</span>'
    st.markdown(f'<div style="line-height:2.4;">{html}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    section_title("Quote Follow-ups")

    cols = st.columns(2)
    for i, f in enumerate(followups):
        with cols[i % 2]:
            status_kind = {"No response": "amber", "Reminder sent": "blue", "Not sent": "grey", "Lost": "red"}.get(f["status"], "grey")
            st.markdown(
                f"""
                <div class="section-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div style="font-weight:700;">{f['quote_id']}</div>
                        {pill(f['status'], status_kind)}
                    </div>
                    <div style="font-size:0.85rem; color:#475569; margin-top:6px;">{f['customer']}</div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:8px;">
                        <span style="color:#64748b;">Value</span><span style="font-weight:600;">£{f['value']:,.0f}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Sent</span><span style="font-weight:600;">{f['sent_days_ago']} days ago</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-top:4px;">
                        <span style="color:#64748b;">Next action</span><span style="font-weight:600;">{f['next_action']}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            c1, c2, c3 = st.columns(3)
            with c1:
                if st.button("Send Now", key=f"send_{f['id']}"):
                    notifications.notify_followup_queued(f["customer"])
            with c2:
                if st.button("Schedule", key=f"sched_{f['id']}"):
                    notifications.demo_info(f"Demo: follow-up scheduled for {f['customer']}.")
            with c3:
                if st.button("Stop", key=f"stop_{f['id']}"):
                    notifications.demo_info(f"Demo: follow-up stopped for {f['customer']}.")

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    section_title("Generate Customer Follow-up")

    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        names = [f["customer"] for f in followups]
        selected = st.selectbox("Customer", names)
        f = next(x for x in followups if x["customer"] == selected)
        st.markdown(f"**Quote:** {f['quote_id']}")
        st.markdown(f"**Value:** £{f['value']:,.0f}")
        st.markdown(f"**Days since quote:** {f['sent_days_ago']}")

        if st.button("Generate Message", type="primary"):
            msg = ai.generate_followup_message(
                f["customer"], f["quote_id"], f"your transfer", f["sent_days_ago"]
            )
            st.session_state.generated_followup = msg

        if "generated_followup" in st.session_state and st.session_state.generated_followup:
            st.text_area("Generated message (DEMO)", st.session_state.generated_followup, height=140)
            c1, c2, c3 = st.columns(3)
            with c1:
                if st.button("Copy Message"):
                    notifications.demo_success("Message copied to clipboard (demo).")
            with c2:
                if st.button("Send Demo Email"):
                    notifications.demo_success("Demo email sent.")
            with c3:
                if st.button("Regenerate"):
                    st.session_state.generated_followup = ai.generate_followup_message(
                        f["customer"], f["quote_id"], "your transfer", f["sent_days_ago"]
                    )
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Page: AI Assistant
# ---------------------------------------------------------------------------
def page_ai_assistant():
    st.markdown("# ChauffeurFlow AI")
    st.markdown(
        '<div style="color:#64748b; margin-bottom:18px;">Ask questions about your operations, or paste a customer message to parse.</div>',
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs(["Operations Assistant", "AI Enquiry Parser", "Automation Center"])

    # --- Tab 1: Chat ---
    with tab1:
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        example_questions = [
            "Which bookings need attention today?",
            "Which quotes have not received a response?",
            "Show me tomorrow's airport transfers.",
            "Which customers have outstanding balances?",
            "Draft a follow-up for Oliver.",
            "Which drivers are available at 6 PM?",
        ]
        st.markdown("**Try asking:**")
        cols = st.columns(3)
        for i, q in enumerate(example_questions):
            with cols[i % 3]:
                if st.button(q, key=f"ex_{i}", use_container_width=True):
                    st.session_state.chat_history.append(("user", q))
                    response = ai.answer_question(q)
                    st.session_state.chat_history.append(("assistant", response))
                    st.rerun()

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        for role, msg in st.session_state.chat_history:
            if role == "user":
                st.markdown(
                    f'<div style="background:#eff6ff; border-radius:10px; padding:10px 14px; margin-bottom:8px;">'
                    f'<div style="font-size:0.7rem; color:#1e40af; font-weight:700;">YOU</div>'
                    f'<div style="font-size:0.9rem;">{msg}</div></div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:10px; padding:10px 14px; margin-bottom:8px;">'
                    f'<div style="font-size:0.7rem; color:#475569; font-weight:700;">CHAUFFEURFLOW AI</div>'
                    f'<div style="font-size:0.9rem;">{msg}</div></div>',
                    unsafe_allow_html=True,
                )

        with st.form("chat_form", clear_on_submit=True):
            user_input = st.text_input("Ask a question", placeholder="e.g. Which quotes have not received a response?")
            submitted = st.form_submit_button("Send", type="primary")
            if submitted and user_input.strip():
                st.session_state.chat_history.append(("user", user_input.strip()))
                response = ai.answer_question(user_input.strip())
                st.session_state.chat_history.append(("assistant", response))
                st.rerun()

    # --- Tab 2: Enquiry parser ---
    with tab2:
        st.markdown("### Paste Customer Message")
        st.caption("Paste a free-text enquiry and ChauffeurFlow AI will extract structured fields.")
        default_text = (
            "Hi, we're arriving at Edinburgh Airport at 7:30pm on 22 September. "
            "There are 4 of us with luggage and we'd like to travel to Gleneagles."
        )
        text = st.text_area("Customer message", value=default_text, height=120)

        if st.button("Analyze Enquiry", type="primary"):
            parsed = ai.parse_enquiry_text(text)
            st.session_state.parsed_ai = parsed

        if "parsed_ai" in st.session_state and st.session_state.parsed_ai:
            p = st.session_state.parsed_ai
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            section_title("Extracted Information")
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"**Service:** {p['service']}")
                st.markdown(f"**Airport:** {p['airport'] or '—'}")
                st.markdown(f"**Arrival:** {p['arrival_time'] or '—'}")
                st.markdown(f"**Date:** {calculations.format_date_uk(p['date']) if p['date'] else '—'}")
            with c2:
                st.markdown(f"**Passengers:** {p['passengers'] or '—'}")
                st.markdown(f"**Destination:** {p['destination'] or '—'}")
                st.markdown(f"**Luggage:** {p['luggage']}")
                st.markdown(f"**Suggested Vehicle:** {p['suggested_vehicle']}")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            if st.button("Create Enquiry", type="primary"):
                database.create_enquiry(
                    p.get("customer", "New Customer"),
                    p.get("pickup") or "—",
                    p.get("destination") or "—",
                    p.get("date") or str(demo_data.DEMO_TODAY.date()),
                    p.get("passengers") or 1,
                    p.get("service", "Airport Transfer"),
                    "New",
                    0,
                    str(demo_data.DEMO_TODAY.date()),
                )
                notifications.demo_success("Demo enquiry created from AI parse.")
                st.session_state.parsed_ai = None
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    # --- Tab 3: Automation center ---
    with tab3:
        st.markdown("### Automation Center")
        st.caption("Configure demo automation rules. Toggles only affect local demo state.")
        automations = [
            ("New enquiry", "Create customer → Create enquiry → Notify operations"),
            ("Quote sent", "Wait 24 hours → Follow up"),
            ("Booking confirmed", "Notify driver → Send customer confirmation"),
            ("Airport booking", "Create pickup checklist → Assign driver"),
            ("Trip completed", "Update payment → Request review"),
        ]
        for i, (name, desc) in enumerate(automations):
            with st.container():
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                c1, c2 = st.columns([3, 1])
                with c1:
                    st.markdown(f"**{name}**")
                    st.markdown(f'<div style="font-size:0.82rem; color:#64748b;">{desc}</div>', unsafe_allow_html=True)
                with c2:
                    st.toggle("On", value=True, key=f"auto_{i}")
                st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------
if page == "Overview":
    page_overview()
elif page == "Enquiries":
    page_enquiries()
elif page == "Quotes":
    page_quotes()
elif page == "Bookings":
    page_bookings()
elif page == "Drivers":
    page_drivers()
elif page == "Vehicles":
    page_vehicles()
elif page == "Customers":
    page_customers()
elif page == "Airport Transfers":
    page_airport_transfers()
elif page == "Payments":
    page_payments()
elif page == "Follow-ups":
    page_followups()
elif page == "AI Assistant":
    page_ai_assistant()

# ---------------------------------------------------------------------------
# Global search (footer)
# ---------------------------------------------------------------------------
st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)
st.markdown('<div style="border-top:1px solid #e2e8f0; padding-top:16px;"></div>', unsafe_allow_html=True)
search_query = st.text_input("Global search — customers, bookings, quotes, airports, destinations, drivers...", key="global_search")

if search_query.strip():
    q = search_query.strip().lower()
    results = []
    for b in database.get_bookings():
        if q in b["id"].lower() or q in b["customer"].lower() or q in b["pickup"].lower() or q in b["destination"].lower() or q in b["driver"].lower():
            results.append(("Booking", f"{b['id']} — {b['customer']} — {b['pickup']} → {b['destination']}"))
    for qt in database.get_quotes():
        if q in qt["id"].lower() or q in qt["customer"].lower() or q in qt["journey"].lower():
            results.append(("Quote", f"{qt['id']} — {qt['customer']} — {qt['journey']} — £{qt['value']:,.0f}"))
    for c in database.get_customers():
        if q in c["name"].lower() or q in c["email"].lower():
            results.append(("Customer", f"{c['name']} — {c['email']} — {c['type']}"))
    for t in database.get_airport_transfers():
        if q in t["flight"].lower() or q in t["airport"].lower() or q in t["destination"].lower():
            results.append(("Airport", f"{t['flight']} — {t['airport']} — {t['passenger']} — {t['destination']}"))

    if results:
        st.markdown(f"**{len(results)} result(s)**")
        for kind, text in results[:15]:
            st.markdown(f"- `{kind}` — {text}")
    else:
        st.caption("No matching records found.")

# Footer
st.markdown(
    """
    <div style="text-align:center; color:#94a3b8; font-size:0.75rem; padding:20px 0 10px 0;">
        ChauffeurFlow AI — GLT Demo Environment · All data is fictional · Not an official GLT system
    </div>
    """,
    unsafe_allow_html=True,
)