# 🍽️ Food Log

A simple, secure, mobile-friendly web application for tracking your daily meals, gym activity, and weight using **Streamlit** and **Google Sheets**.

---

## ✨ Features

- 🔐 **Password-Protected Login** - Secure access with session-based authentication
- 📝 **Easy Data Entry** - Record meals (Morning, Afternoon, Evening, Night), gym activity, and weight
- 📊 **Smart Dashboard** - View all entries in a clean table with date range filtering
- 📅 **Auto Update or Append** - Same date = update existing entry; new date = add new row
- 📥 **Excel Export** - Download filtered entries as Excel file (.xlsx)
- 📱 **Mobile-Friendly** - Fully responsive design works on all screen sizes
- 🎨 **Dark Theme** - Easy on the eyes with professional styling
- 🔒 **Secure Credentials** - Google Sheets integration with service account (no hardcoding)
- ⚡ **Fast & Lightweight** - Built with Streamlit for quick performance

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Cloud project with Sheets API enabled
- Existing Google Sheet with these columns:
  - `Date`, `Morning`, `Afternoon`, `Evening`, `Night`, `Gym`, `Est. Calories Intake`, `Weight`

### Installation

1. **Clone or download this project**
   ```bash
   cd FoodLog
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Google Sheets credentials** (see [Setup Guide](#setup-guide) below)

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   ```
   http://localhost:8501
   ```

---

## 📋 Setup Guide

### Step 1: Google Cloud Project Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable these APIs:
   - **Google Sheets API**
   - **Google Drive API**

### Step 2: Create Service Account

1. Go to **APIs & Services > Credentials**
2. Click **CREATE CREDENTIALS > Service Account**
3. Fill in the name (e.g., `foodlog-app`)
4. Click **CREATE AND CONTINUE**
5. Skip optional steps and click **DONE**

### Step 3: Generate Service Account Key

1. Go to **APIs & Services > Credentials**
2. Click on the service account you created
3. Go to **KEYS** tab
4. Click **ADD KEY > Create new key**
5. Select **JSON** and click **CREATE**
6. The JSON file will download automatically

### Step 4: Share Google Sheet with Service Account

1. Open the JSON key file you downloaded
2. Find the `client_email` field (looks like: `foodlog-app@project-id.iam.gserviceaccount.com`)
3. Open your Google Sheet
4. Click **Share** and add the service account email
5. Grant **Editor** access

### Step 5: Configure Streamlit Secrets

1. Create a file: `.streamlit/secrets.toml`
2. Add your credentials:

```toml
google_credentials = {
    "type": "service_account",
    "project_id": "your-project-id",
    "private_key_id": "your-private-key-id",
    "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
    "client_email": "foodlog-app@your-project-id.iam.gserviceaccount.com",
    "client_id": "your-client-id",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/foodlog-app%40your-project-id.iam.gserviceaccount.com"
}

google_sheet_id = "your-sheet-id-from-url"
```

> **⚠️ Important:** Never commit `.streamlit/secrets.toml` to git! It's already in `.gitignore`.

---

## 🔐 Login & Authentication

**Default Password:** `4888`

- Login page appears first with centered design
- Password verified using `st.session_state`
- Session persists until logout or browser close
- Logout button available in sidebar after login

> To change the password, edit line 25 in `app.py`:
> ```python
> CORRECT_PASSWORD = "your-new-password"
> ```

---

## 📱 Usage

### Add Entry (Tab 1)

1. Select a date (defaults to today)
2. Enter meals in each time slot:
   - 🍳 **Morning** - Breakfast items
   - 🍱 **Afternoon** - Lunch items
   - ☕ **Evening** - Snacks/drinks
   - 🌙 **Night** - Dinner items
3. Select **Gym** activity (Yes/No)
4. Enter **Est. Calories Intake** (manual entry, not calculated)
5. Enter **Weight** in kg
6. Click **💾 Save Entry**

**Smart Updates:**
- Same date + existing row = **Update** that row
- New date = **Append** new row to sheet

### Dashboard (Tab 2)

1. View all logged entries in a clean table
2. Filter by date range:
   - Select **Start Date** and **End Date**
   - Table updates automatically
3. Download entries as Excel:
   - Click **📥 Download Excel**
   - File includes only filtered entries
   - Filename format: `FoodLog_YYYYMMDD_YYYYMMDD.xlsx`

---

## 📂 Project Structure

```
FoodLog/
├── app.py                       # Main application (550+ lines)
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── .gitignore                   # Git ignore rules
└── .streamlit/
    ├── config.toml              # Streamlit config
    └── secrets.toml             # Credentials (not in git)
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.28.1+ | Web framework |
| gspread | 5.12.0+ | Google Sheets client |
| google-auth | 2.25.2+ | Google authentication |
| pandas | 2.1.3+ | Data manipulation |
| openpyxl | 3.11.0+ | Excel export |

**Install all:**
```bash
pip install -r requirements.txt
```

---

## 🎨 UI/UX Features

### Responsive Design
- ✅ Works on mobile (375px+)
- ✅ Works on tablet (768px+)
- ✅ Works on desktop (1920px+)
- ✅ Adjusts layout based on screen size

### Dark Theme
- 📌 Professional dark background
- 📌 Easy on the eyes
- 📌 High contrast text

### Login Button Styling
- 🟣 Purple gradient background (`#667eea` → `#764ba2`)
- 🟣 Bold white text
- 🟣 Rounded corners (12px)
- 🟣 Smooth hover lift animation

---

## 🔄 Google Sheets Integration

### How Data is Stored

Each row in your Google Sheet contains:
```
| Date      | Morning | Afternoon | Evening | Night | Gym    | Est. Calories | Weight |
|-----------|---------|-----------|---------|-------|--------|---------------|--------|
| 25/12/2024| Oatmeal | Chicken   | Fruits  | Soup  | 1 hour | 2000          | 75.5   |
```

### Date Format

- **Input Format:** Accepts DD/MM/YYYY, YYYY-MM-DD, MM/DD/YYYY
- **Storage Format:** DD/MM/YYYY
- **Display Format:** DD/MM/YYYY

### Safe Date Handling

- Invalid dates are automatically excluded from dashboard
- Headers (rows with "Date" text) are skipped
- Empty rows are ignored
- Dates are sorted newest-first

---

## 🚀 Deployment

### Option 1: Streamlit Cloud (Recommended)

1. Push project to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io/)
3. Click "New app" and connect your repo
4. Streamlit handles deployment automatically
5. Add secrets in app settings (copy `.streamlit/secrets.toml`)

### Option 2: Heroku

```bash
# Create Procfile
echo "web: streamlit run --server.port=\$PORT --server.address=0.0.0.0 app.py" > Procfile

# Deploy
heroku login
heroku create your-app-name
git push heroku main
heroku config:set STREAMLIT_SECRETS_GOOGLE_CREDENTIALS='{"type":"service_account",...}'
heroku config:set STREAMLIT_SECRETS_GOOGLE_SHEET_ID='your-sheet-id'
```

### Option 3: PythonAnywhere

1. Create account at [PythonAnywhere](https://www.pythonanywhere.com/)
2. Upload project files
3. Create web app with Streamlit
4. Configure environment variables for secrets
5. Reload and access your app

---

## 🐛 Troubleshooting

### "Google credentials not found in Streamlit secrets"
- Ensure `.streamlit/secrets.toml` exists (not `.example`)
- Verify all required fields are present
- Restart the Streamlit app after adding secrets

### "Spreadsheet not found"
- Verify `google_sheet_id` is correct (copy from URL)
- Ensure sheet is shared with service account email
- Check that service account has Editor access

### "Authentication failed"
- Confirm JSON credentials are valid
- Ensure Google Sheets API and Google Drive API are enabled
- Verify private key formatting (preserve newlines)

### "No entries found in selected date range"
- Check that entries exist in that date range
- Verify date format in Google Sheet (should be DD/MM/YYYY)
- Try expanding the date range

### App runs but entries don't save
- Check browser console for errors (F12 > Console)
- Verify Google Sheet column headers match exactly
- Ensure sheet is shared with service account
- Check that service account has write permissions

---

## 🔒 Security

✅ **No hardcoded credentials** - All secrets in `.streamlit/secrets.toml`  
✅ **Service account auth** - Not using personal Google account  
✅ **Session-based login** - Password stored in memory, not cookies  
✅ **HTTPS only** (on Streamlit Cloud)  
✅ **No data logging** - No sensitive data in logs  

**Best Practices:**
- Never commit `.streamlit/secrets.toml` to git
- Rotate service account keys periodically
- Use strong passwords
- Keep dependencies updated

---

## 📝 Examples

### Adding a Meal Entry

```
Date: 25/12/2024
Morning: Oatmeal with berries, 2 eggs
Afternoon: Grilled chicken, brown rice, mixed vegetables
Evening: Apple, Greek yogurt
Night: Fish curry, basmati rice
Gym: 1 hour running + stretching
Est. Calories: 2200 kcal
Weight: 75.5 kg

✅ Entry saved successfully!
```

### Exporting Data

1. Go to Dashboard tab
2. Set date range (e.g., 01/12/2024 to 31/12/2024)
3. Click **📥 Download Excel**
4. Opens in Excel/Google Sheets
5. Ready for analysis or sharing

---

## 🛠️ Development

### Code Structure

```python
# 1. Configuration & Authentication
#    - Page config
#    - Session state (login)
#    - CSS styling

# 2. Login Page
#    - Password input
#    - Validation
#    - Session management

# 3. Google Sheets Connection
#    - Service account authentication
#    - Date normalization

# 4. Data Operations
#    - Save/update entries
#    - Dashboard filtering
#    - Excel export

# 5. Main App
#    - Add Entry tab
#    - Dashboard tab
#    - Error handling
```

### Modifying the App

**Change Password:**
```python
CORRECT_PASSWORD = "your-new-password"  # Line 25
```

**Change Column Order:**
Edit the `records.append()` section in `show_dashboard()` (around line 190)

**Add New Meal Slot:**
Add new `st.text_area()` inputs and update the entry list

**Change Styling:**
Modify CSS in the `st.markdown()` section (lines 25-96)

---

## 🤝 Support

**Having issues?**
1. Check the **Troubleshooting** section above
2. Review Google Sheets API documentation
3. Check Streamlit documentation
4. Verify credentials and permissions

**Common Links:**
- [Streamlit Docs](https://docs.streamlit.io/)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [gspread Docs](https://docs.gspread.org/)

---

## 📄 License

This project is provided as-is for personal use.

---

## 🎯 Next Steps

- ✅ Set up Google Cloud project
- ✅ Create service account and download JSON key
- ✅ Prepare Google Sheet with correct columns
- ✅ Configure `.streamlit/secrets.toml`
- ✅ Run app locally: `streamlit run app.py`
- ✅ Test login and data entry
- ✅ Deploy to Streamlit Cloud or preferred platform
- ✅ Share with others (if deployed)

---

**Made with ❤️ for Rushi's Food Log**

