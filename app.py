
import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime, date
import pandas as pd
from io import BytesIO

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Food Log",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "password_correct" not in st.session_state:
    st.session_state.password_correct = False

# Default password
CORRECT_PASSWORD = "4888"

# Custom CSS for responsiveness and mobile-friendly design
st.markdown("""
    <style>
        /* Responsive layout */
        @media (max-width: 768px) {
            .stApp {
                max-width: 100%;
                padding: 0 10px;
            }
            .stMainBlockContainer {
                max-width: 100%;
                padding: 1rem 0;
            }
        }
        
        /* Responsive columns */
        .stColumns {
            gap: 10px;
        }
        
        /* Responsive buttons */
        .stButton {
            width: 100%;
        }
        
        /* Responsive text areas */
        .stTextArea, .stTextInput, .stNumberInput, .stDateInput, .stSelectbox {
            width: 100%;
        }
        
        /* Login page styling */
        .login-container {
            max-width: 400px;
            margin: 0 auto;
            padding: 2rem;
        }
        
        /* Main content padding */
        .main-content {
            padding: 1rem;
        }
        
        /* Responsive dataframe */
        .stDataFrame {
            width: 100%;
            overflow-x: auto;
        }
        
        /* Login button styling - Using Streamlit key-based selector */
        .st-key-login_btn button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            color: white !important;
            font-weight: bold !important;
            border-radius: 12px !important;
            border: none !important;
            padding: 10px 20px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
            text-shadow: none !important;
        }
        
        .st-key-login_btn button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6) !important;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        }
        
        .st-key-login_btn button:active {
            transform: translateY(0) !important;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        }
        
        .st-key-login_btn button:focus {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            outline: none !important;
        }
    </style>
""", unsafe_allow_html=True)

# ---------------- LOGIN PAGE ----------------

def show_login_page():
    """Display the login page."""
    col_center = st.columns([1, 2, 1])[1]
    
    with col_center:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        st.markdown("# 👋 Welcome Back, Rushi!")
        st.caption("Every meal matters. Every day counts. 💪")
        st.markdown("<hr>", unsafe_allow_html=True)
        
        password_input = st.text_input(
            "Enter Password",
            type="password",
            placeholder="Enter your password"
        )
        
        login_button = st.button("Login", use_container_width=True, key="login_btn")
        
        if login_button:
            if password_input == CORRECT_PASSWORD:
                st.session_state.logged_in = True
                st.session_state.password_correct = True
                st.success("✅ Login successful!")
                st.rerun()
            else:
                st.error("❌ Incorrect password. Please try again.")
        
        st.markdown("</div>", unsafe_allow_html=True)

# If not logged in, show login page and stop
if not st.session_state.logged_in:
    show_login_page()
    st.stop()

# If logged in, show main app with logout button

# Add logout button in sidebar
with st.sidebar:
    st.markdown("### Account")
    logout_button = st.button("🚪 Logout", use_container_width=True, key="logout_btn")
    
    if logout_button:
        st.session_state.logged_in = False
        st.session_state.password_correct = False
        st.success("✅ Logged out successfully!")
        st.rerun()

st.title("🍽️Food Log")
st.caption("Track your meals, gym activity and weight.")

# ---------------- GOOGLE SHEETS CONNECTION ----------------

@st.cache_resource
def get_worksheet():
    credentials = Credentials.from_service_account_info(
        dict(st.secrets["google_credentials"]),
        scopes=[
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]
    )

    client = gspread.authorize(credentials)

    spreadsheet = client.open_by_key(
        st.secrets["google_sheet_id"]
    )

    return spreadsheet.get_worksheet(0)


def normalize_date(value):
    """Convert supported date formats into DD/MM/YYYY."""
    value = str(value).strip()

    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(value, fmt).strftime("%d/%m/%Y")
        except ValueError:
            pass

    return value


# ---------------- SAVE / UPDATE ENTRY ----------------

def save_entry(worksheet, entry):
    rows = worksheet.get_all_values()
    selected_date = entry[0]

    existing_row = None

    for index, row in enumerate(rows):
        if row and normalize_date(row[0]) == selected_date:
            existing_row = index + 1
            break

    if existing_row:
        worksheet.update(
            range_name=f"A{existing_row}:H{existing_row}",
            values=[entry]
        )
        return "Entry updated successfully!"

    worksheet.append_row(entry)
    return "New entry saved successfully!"


# ---------------- DASHBOARD ----------------

def show_dashboard(worksheet):
    st.subheader("📊 Food Log Dashboard")

    rows = worksheet.get_all_values()

    # Your existing sheet has no header row.
    # Each row contains: Date, Morning, Afternoon, Evening,
    # Night, Gym, Est. Calories Intake, Weight.

    records = []

    for row in rows:
        if not row or not row[0].strip():
            continue

        # Skip header row (case-insensitive check for "Date")
        if row[0].strip().lower() == "date":
            continue

        row = row + [""] * (8 - len(row))

        records.append({
            "Date": normalize_date(row[0]),
            "Morning": row[1],
            "Afternoon": row[2],
            "Evening": row[3],
            "Night": row[4],
            "Gym": row[5],
            "Est. Calories Intake": row[6],
            "Weight": row[7]
        })

    if not records:
        st.info("No food log entries found yet.")
        return

    # Convert to DataFrame
    df = pd.DataFrame(records)

    # Safely parse dates, coerce invalid dates to NaT
    df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y", errors="coerce")

    # Remove rows with invalid dates
    df = df.dropna(subset=["Date"])

    if len(df) == 0:
        st.error("❌ No valid date entries found. Please check your data format.")
        return

    # Sort by date (newest first)
    df = df.sort_values("Date", ascending=False)

    # Date range filter
    st.markdown("### 🔍 Filter by Date Range")
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=df["Date"].min().date(),
            key="filter_start"
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=df["Date"].max().date(),
            key="filter_end"
        )

    # Filter records based on date range
    start_datetime = pd.Timestamp(start_date)
    end_datetime = pd.Timestamp(end_date)
    filtered_df = df[(df["Date"] >= start_datetime) & (df["Date"] <= end_datetime)].copy()

    # Convert Date back to string format for display
    filtered_df["Date"] = filtered_df["Date"].dt.strftime("%d/%m/%Y")

    st.divider()

    if len(filtered_df) == 0:
        st.warning("No entries found in the selected date range.")
        return

    # Display table
    st.markdown("### 📋 Food Log Entries")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)

    st.divider()

    # Download Excel button
    if len(filtered_df) > 0:
        # Create Excel file in memory
        output = BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            filtered_df.to_excel(writer, sheet_name="Food Log", index=False)
        output.seek(0)

        st.download_button(
            label="📥 Download Excel",
            data=output.getvalue(),
            file_name=f"FoodLog_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )


# ---------------- MAIN APPLICATION ----------------

try:
    worksheet = get_worksheet()

    tab1, tab2 = st.tabs(["➕ Add Entry", "📊 Dashboard"])

    with tab1:
        st.subheader("Add Daily Food Log")

        with st.form("food_log_form"):

            entry_date = st.date_input(
                "Date",
                value=date.today()
            )

            st.markdown("### 🍽️ Meals")

            morning = st.text_area("Morning", key="morning_input")
            afternoon = st.text_area("Afternoon", key="afternoon_input")
            evening = st.text_area("Evening", key="evening_input")
            night = st.text_area("Night", key="night_input")

            st.markdown("### 🏋️ Activity & Health")

            gym = st.selectbox("Gym", ["Yes", "No"])

            calories = st.text_input(
                "Est. Calories Intake",
                placeholder="Example: 2025 kcal"
            )

            weight = st.text_input(
                "Weight",
                placeholder="Example: 98.9 KG"
            )

            submitted = st.form_submit_button(
                "💾 Save Entry",
                use_container_width=True
            )

            if submitted:

                if not any([
                    morning.strip(),
                    afternoon.strip(),
                    evening.strip(),
                    night.strip(),
                    calories.strip(),
                    weight.strip()
                ]):
                    st.warning("Please enter at least one detail.")
                else:
                    entry = [
                        entry_date.strftime("%d/%m/%Y"),
                        morning.strip(),
                        afternoon.strip(),
                        evening.strip(),
                        night.strip(),
                        gym,
                        calories.strip(),
                        weight.strip()
                    ]

                    try:
                        message = save_entry(worksheet, entry)
                        st.success(message)
                        st.cache_data.clear()
                    except Exception as error:
                        st.error(f"Unable to save entry: {error}")

    with tab2:
        show_dashboard(worksheet)

except Exception as e:
    st.error(f"Google Sheets connection error: {repr(e)}")
    st.info(
        "Check your Google credentials, Sheet ID and sharing permissions."
    )
