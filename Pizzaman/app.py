from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from services import verify_credentials, initiate_login, verify_otp, get_user_role, check_domain, log_incident, get_incidents
import functools

app = Flask(__name__)
app.secret_key = 'pizzaman_secret_key_secure_random'

# --- RBAC Decorator ---
def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return view(**kwargs)
    return wrapped_view

def role_required(required_role):
    def decorator(view):
        @functools.wraps(view)
        def wrapped_view(**kwargs):
            if 'user' not in session:
                return redirect(url_for('login'))
            if session.get('role') != required_role and session.get('role') != 'Admin': # Admin accesses all
                flash("Access Denied: You do not have permission to view this resource.", "danger")
                log_incident(session['user'], "Unauthorized Access Attempt", f"User tried to access {required_role} area")
                return redirect(url_for('dashboard'))
            return view(**kwargs)
        return wrapped_view
    return decorator

# --- Routes ---

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if verify_credentials(username, password):
            # Generate OTP
            otp = initiate_login(username)
            # Store partial auth state
            session['pre_auth_user'] = username
            # In real world, OTP is sent to device. Here we pass it to template for demo.
            return render_template('otp.html', username=username, demo_otp=otp) 
        else:
            flash("Invalid username or password", "danger")
            log_incident(username if username else "Unknown", "Failed Login", "Invalid credentials")
            return render_template('login.html')
            
    return render_template('login.html')

@app.route('/verify-otp', methods=['POST'])
def verify_otp_route():
    username = session.get('pre_auth_user')
    otp_input = request.form.get('otp')
    
    if not username:
        return redirect(url_for('login'))
        
    if verify_otp(username, otp_input):
        session.pop('pre_auth_user', None)
        session['user'] = username
        session['role'] = get_user_role(username)
        log_incident(username, "Login Success", "User logged in successfully")
        return redirect(url_for('dashboard'))
    else:
        flash("Invalid OTP", "danger")
        log_incident(username, "Failed Login", "Invalid OTP")
        return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    incidents = []
    if session.get('role') == 'Admin':
        incidents = get_incidents()
    return render_template('dashboard.html', user=session['user'], role=session['role'], incidents=incidents)

@app.route('/logout')
def logout():
    user = session.get('user')
    if user:
        log_incident(user, "Logout", "User logged out")
    session.clear()
    return redirect(url_for('login'))

# --- API for Phishing Detection ---
@app.route('/api/check-domain', methods=['POST'])
@login_required
def api_check_domain():
    data = request.json
    domain = data.get('domain', '')
    result = check_domain(domain)
    
    # Log if phishing
    if result['status'] == 'warning':
        log_incident(session['user'], "Phishing Alert", f"Checked suspicious domain: {domain}")
        
    return jsonify(result)

# --- Lock Screen ---
@app.route('/lock')
@login_required
def lock_screen():
    user = session['user']
    # We keep the user in session but maybe set a flag 'locked'
    # Or just logout for simplicity as "Screen Lock" usually requires re-auth
    # The report says "screen locking which prevents unauthorized access". 
    # A simple re-auth page is best.
    session['locked'] = True
    return render_template('lock_screen.html', user=user)

@app.route('/unlock', methods=['POST'])
def unlock_screen():
    password = request.form.get('password')
    user = session.get('user')
    if verify_credentials(user, password):
        session.pop('locked', None)
        return redirect(url_for('dashboard'))
    else:
        flash("Invalid password", "danger")
        return render_template('lock_screen.html', user=user)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
