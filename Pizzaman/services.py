import random
import time
from datetime import datetime
import os

# --- Data Stores (Mock Database) ---
USERS = {
    "cashier01": {"password": "Cashier@123", "role": "Cashier"},
    "admin01": {"password": "Admin@456", "role": "Admin"},
    "rider01": {"password": "Rider@789", "role": "Rider"}
}

OFFICIAL_DOMAINS = [
    "pizzamanchickenman.com",
    "www.pizzamanchickenman.com",
    "chrisb.app"
]

OTP_STORE = {} # username -> otp

# --- Authentication & OTP ---

def generate_otp():
    return random.randint(100000, 999999)

def verify_credentials(username, password):
    if username in USERS and USERS[username]["password"] == password:
        return True
    return False

def initiate_login(username):
    if username in USERS:
        otp = generate_otp()
        OTP_STORE[username] = otp
        # In a real system, send OTP via SMS/Email. 
        # Here we return it to display/log for demo purposes as per the console app snippet.
        print(f"DEBUG: OTP for {username} is {otp}") 
        return otp
    return None

def verify_otp(username, otp_input):
    if username in OTP_STORE and OTP_STORE[username] == int(otp_input):
        del OTP_STORE[username] # One time use
        return True
    return False

def get_user_role(username):
    return USERS.get(username, {}).get("role")

# --- Phishing Detection ---

def check_domain(domain):
    if not domain:
        return {"status": "warning", "message": "⚠ Invalid Input"}

    # Robust normalization
    domain = domain.lower().strip()
    
    # Remove protocol
    if domain.startswith("https://"):
        domain = domain[8:]
    elif domain.startswith("http://"):
        domain = domain[7:]
        
    # Remove path
    domain = domain.split('/')[0]
    
    # Remove port if present
    domain = domain.split(':')[0]
    
    # Remove trailing dot
    domain = domain.rstrip('.')
    
    # Check logic
    is_safe = False
    
    # 1. Direct match
    if domain in OFFICIAL_DOMAINS:
        is_safe = True
        
    # 2. Check root/www variations
    if not is_safe:
        if domain.startswith("www."):
            root_domain = domain[4:]
            if root_domain in OFFICIAL_DOMAINS:
                is_safe = True
        else:
            www_domain = "www." + domain
            if www_domain in OFFICIAL_DOMAINS:
                is_safe = True

    if is_safe:
        return {"status": "safe", "message": "Safe ✔ Official Website"}
    else:
        return {"status": "warning", "message": "⚠ Warning: Potential Phishing Site Detected"}

# --- Incident Logging ---

LOG_FILE = "pizzaman_incidents.log"

def log_incident(user, incident_type, details):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record = f"{timestamp} | {user} | {incident_type} | {details}\n"
    
    # Ensure file exists
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            pass

    with open(LOG_FILE, "a") as file:
        file.write(record)
    
    return True

def get_incidents():
    incidents = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as file:
            for line in file:
                parts = line.strip().split(" | ")
                if len(parts) >= 4:
                    incidents.append({
                        "timestamp": parts[0],
                        "user": parts[1],
                        "type": parts[2],
                        "details": parts[3]
                    })
    return incidents
