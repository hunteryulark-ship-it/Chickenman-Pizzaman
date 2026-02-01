# Pizzaman Physical & Digital Access Control Management System (PDACMS)

A secure web-based access control system designed for Pizzaman Chickenman operations. This system manages User Roles (Admin, Cashier, Rider), Secure Login with OTP, Phishing Detection, and Incident Logging.

## 🚀 Quick Start (Cross-Platform)

You can run this project on Windows, macOS, or Linux.

### Prerequisites
1.  **Python 3.x**: Ensure Python is installed. [Download Python](https://www.python.org/downloads/)
2.  **Node.js (Optional)**: If you want to use the `npm run dev` command. [Download Node.js](https://nodejs.org/)

### 📦 Installation

1.  **Unzip/Clone** the project folder.
2.  **Open a terminal** in the project folder.
3.  **Install Python Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Or if you have Node.js installed:*
    ```bash
    npm run setup
    ```

### ▶️ How to Run

**Option 1: Using NPM (Recommended)**
```bash
npm run dev
```

**Option 2: Using Python directly**
```bash
python app.py
```
*(Note: On macOS/Linux, you might need to use `python3` instead of `python`)*

### 🔑 Login Credentials (Demo)

| Role | Username | Password |
| :--- | :--- | :--- |
| **Admin** | `admin01` | `Admin@456` |
| **Cashier** | `cashier01` | `Cashier@123` |
| **Rider** | `rider01` | `Rider@789` |

### 🛠 System Features
-   **Role-Based Access Control (RBAC)**: Different views for Admins, Cashiers, and Riders.
-   **Two-Factor Authentication (2FA)**: Simulated OTP verification.
-   **Phishing Threat Monitor**: Check if a domain is an official Pizzaman channel.
-   **Security Incident Logging**: Tracks failed logins and unauthorized access attempts.
-   **Screen Lock**: Securely lock the terminal when unattended.

### 📂 Project Structure
-   `app.py`: Main Flask application entry point.
-   `services.py`: Core logic for authentication, security, and logging.
-   `templates/`: HTML frontend files (Login, Dashboard, Lock Screen).
-   `static/`: CSS and assets.
-   `requirements.txt`: Python dependency list.
