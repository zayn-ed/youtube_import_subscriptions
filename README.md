# YouTube Subscriptions Importer

A fast, lightweight CLI application built in Python to bulk-import and subscribe to YouTube channels using an exported Google Takeout `subscriptions.csv` file via the official **YouTube Data API v3**.

---

## 🚀 Overview

If you are switching YouTube accounts or migrating subscriptions, YouTube does not provide a native one-click restore feature. This tool automates the entire process safely using official OAuth 2.0 desktop authorization.

### Key Features
* **Automated Processing:** Iterates through `subscriptions.csv` and auto-subscribes sequentially.
* **Quota & Error Management:** Automatically skips already subscribed channels (`subscriptionDuplicate`) and catches daily API quota limits (`quotaExceeded`).
* **Privacy & Security First:** Runs 100% locally on your machine. API keys and authorization tokens are strictly kept out of version control.

---

## 🛠️ How It Works for End Users

Anyone cloning this repository to import their own subscriptions should follow these steps:

### 1. Prerequisites
* Python 3.10 or higher installed.
* A Google Cloud account to generate YouTube Data API v3 credentials.

### 2. Setup Environment
```bash
# Clone the repository
git clone [https://github.com/zayn-ed/youtube_import_subscriptions.git](https://github.com/zayn-ed/youtube_import_subscriptions.git)
cd youtube_import_subscriptions

# Create & activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install required dependencies
pip install google-api-python-client google-auth-oauthlib google-auth-httplib2
```

### 3. Obtain Required Credentials & Data
Place the following **two files** in the project's root folder:

1. **`subscriptions.csv`**: Exported via [Google Takeout](https://takeout.google.com/) (Select *YouTube and YouTube Music* > *subscriptions*).
2. **`client_secret.json`**: Generated via [Google Cloud Console](https://console.cloud.google.com/) (Enable *YouTube Data API v3* > Create *OAuth 2.0 Client ID* for Desktop App > Add your email under *Test Users*).

### 4. Run the Utility
```bash
python "python youtube subcribe tool.py"
```

* On the first run, a browser window will pop up asking for Google OAuth authorization.
* Log in with the target YouTube account and grant access.
* The script will process the CSV and start subscribing channel by channel.

---

## 📌 API Quota Limits
YouTube Data API v3 has a default free quota of **10,000 units per day**. Each subscription action costs **50 units**, meaning you can import up to **200 channels per day**. If you have more channels, simply run the script again the next day!

---

## 🛡️ License

This project is open-source software licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.