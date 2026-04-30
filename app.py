from flask import Flask, render_template, request, redirect, session, url_for, flash
import mysql.connector
from datetime import datetime  # Add this import at the top

app = Flask(__name__)
app.secret_key = 'smartcampus123'

# -----------------------------
# Database Connection (Improved)
# -----------------------------
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="aict_man",
            autocommit=False
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        return None

# -----------------------------
# Check Database Tables (Optional helper)
# -----------------------------
def check_tables():
    try:
        db = get_db_connection()
        if db:
            cursor = db.cursor()
            # Check if users table exists
            cursor.execute("SHOW TABLES LIKE 'users'")
            users_exists = cursor.fetchone()
            # Check if complaints table exists
            cursor.execute("SHOW TABLES LIKE 'complaints'")
            complaints_exists = cursor.fetchone()
            # Check if resources table exists
            cursor.execute("SHOW TABLES LIKE 'resources'")
            resources_exists = cursor.fetchone()
            # Check if admins table exists
            cursor.execute("SHOW TABLES LIKE 'admins'")
            admins_exists = cursor.fetchone()
            
            cursor.close()
            db.close()
            
            return users_exists and complaints_exists and resources_exists and admins_exists
    except Exception as e:
        print(f"Error checking tables: {e}")
        return False

# -----------------------------
# Home Page
# -----------------------------
@app.route('/')
def index():
    return render_template('index.html')

# -----------------------------
# Register Page (Improved with better error handling)
# -----------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        
        # Basic validation
        if not name or not email or not password:
            flash("All fields are required!", "danger")
            return redirect(url_for('register'))
        
        db = get_db_connection()
        if not db:
            flash("Database connection failed. Please try again.", "danger")
            return redirect(url_for('register'))
        
        cursor = db.cursor(dictionary=True)
        
        try:
            # Check if email already exists
            cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
            existing_user = cursor.fetchone()
            
            if existing_user:
                flash("Email already registered. Try logging in.", "danger")
                return redirect(url_for('register'))
            
            # Insert new user
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                (name, email, password)
            )
            db.commit()
            flash("Registration successful! Please login.", "success")
            return redirect(url_for('login'))
            
        except mysql.connector.Error as err:
            db.rollback()
            flash(f"Registration failed: {err}", "danger")
            return redirect(url_for('register'))
        finally:
            cursor.close()
            db.close()
    
    return render_template('register.html')

# -----------------------------
# -----------------------------
# Login Page (Fixed with Full Debugging)
# -----------------------------
@app.route('/login', methods=['GET'])
def login():
    print(f"🟡 DEBUG: Student login page accessed")
    return render_template('login.html')

@app.route('/student-login', methods=['POST'])
def student_login():
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()
    
    print(f"🟡 DEBUG: Student login attempt")
    print(f"🟡 DEBUG: Email: {email}")
    print(f"🟡 DEBUG: Password provided: {'Yes' if password else 'No'}")
    
    # Basic validation
    if not email or not password:
        print("🔴 DEBUG: Email or password missing")
        flash("Please enter both email and password.", "danger")
        return render_template('login.html', email=email)
    
    # Database connection
    try:
        db = get_db_connection()
        if db is None:
            print("🔴 DEBUG: Database connection failed")
            flash("Database connection failed. Please try again.", "danger")
            return render_template('login.html', email=email)
    except Exception as db_err:
        print(f"🔴 DEBUG: Database connection error: {db_err}")
        flash("Database connection error. Please try again.", "danger")
        return render_template('login.html', email=email)
    
    cursor = None
    try:
        cursor = db.cursor(dictionary=True)
        
        # First, check if this is an admin trying to login as student
        cursor.execute("SELECT * FROM admins WHERE admin_email = %s", (email,))
        admin = cursor.fetchone()
        
        if admin:
            print(f"🔴 DEBUG: Admin tried to login through student form: {email}")
            flash("Admins must use the Admin Login page.", "warning")
            return render_template('login.html', email=email)
        
        # Check if email exists in users table
        print(f"🟡 DEBUG: Checking email in users table: {email}")
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user_with_email = cursor.fetchone()
        
        if not user_with_email:
            print(f"🔴 DEBUG: Email not found in database: {email}")
            flash("Invalid email or password.", "danger")
            return render_template('login.html', email=email)
        
        print(f"🟢 DEBUG: Email found in users table")
        
        # Check password
        cursor.execute(
            "SELECT * FROM users WHERE email = %s AND password = %s",
            (email, password)
        )
        user = cursor.fetchone()
        
        if user:
            print(f"🟢 DEBUG: Password correct! User found: {user['name']}")
            print(f"🟢 DEBUG: User ID: {user['id']}")
            
            # Set session
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_email'] = user['email']
            session['is_admin'] = False  # Explicitly set as not admin
            
            flash(f"Welcome back, {user['name']}!", "success")
            print(f"🟢 DEBUG: Redirecting to dashboard...")
            return redirect(url_for('dashboard'))
        else:
            print(f"🔴 DEBUG: Password incorrect for email: {email}")
            flash("Invalid email or password.", "danger")
            return render_template('login.html', email=email)
            
    except mysql.connector.Error as err:
        print(f"🔴 DEBUG: MySQL Error: {err}")
        flash(f"Database error: {err}", "danger")
        return render_template('login.html', email=email)
    except Exception as e:
        print(f"🔴 DEBUG: Unexpected error: {e}")
        flash(f"An unexpected error occurred: {e}", "danger")
        return render_template('login.html', email=email)
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()
    
    print(f"🟡 DEBUG: GET request to login page")
    return render_template('login.html')


# -----------------------------
# Admin Login Page
# -----------------------------
@app.route('/admin-login-page')
def admin_login_page():
    print(f"🟡 DEBUG: Admin login page accessed")
    return render_template('admin_login.html')

@app.route('/admin-login', methods=['POST'])
def admin_login():
    admin_email = request.form.get('admin_email', '').strip()
    admin_password = request.form.get('admin_password', '').strip()
    
    print(f"🟡 DEBUG: Admin login attempt")
    print(f"🟡 DEBUG: Admin Email: {admin_email}")
    
    # Basic validation
    if not admin_email or not admin_password:
        print("🔴 DEBUG: Admin email or password missing")
        flash("Please enter both email and password.", "danger")
        return render_template('admin_login.html')
    
    # Database connection
    try:
        db = get_db_connection()
        if db is None:
            print("🔴 DEBUG: Database connection failed")
            flash("Database connection failed. Please try again.", "danger")
            return render_template('admin_login.html')
    except Exception as db_err:
        print(f"🔴 DEBUG: Database connection error: {db_err}")
        flash("Database connection error. Please try again.", "danger")
        return render_template('admin_login.html')
    
    cursor = None
    try:
        cursor = db.cursor(dictionary=True)
        
        # Check if email exists in admins table
        print(f"🟡 DEBUG: Checking admin credentials in database")
        cursor.execute(
            "SELECT * FROM admins WHERE admin_email = %s AND admin_password = %s",
            (admin_email, admin_password)
        )
        admin = cursor.fetchone()
        
        if admin:
            print(f"🟢 DEBUG: Admin credentials correct! Admin found: {admin['admin_name']}")
            
            # Set admin session
            session['admin_id'] = admin['id']
            session['admin_name'] = admin['admin_name']
            session['admin_email'] = admin['admin_email']
            session['is_admin'] = True  # Explicitly set as admin
            session.pop('user_id', None)  # Remove any student session
            session.pop('user_name', None)
            session.pop('user_email', None)
            
            flash(f"Welcome Admin {admin['admin_name']}!", "success")
            print(f"🟢 DEBUG: Redirecting to admin panel...")
            return redirect(url_for('admin_panel'))
        else:
            print(f"🔴 DEBUG: Invalid admin credentials")
            
            # Check if it's a student trying to login as admin
            cursor.execute("SELECT * FROM users WHERE email = %s", (admin_email,))
            student = cursor.fetchone()
            
            if student:
                print(f"🔴 DEBUG: Student tried to login through admin form: {admin_email}")
                flash("Students must use the Student Login page.", "warning")
            else:
                flash("Invalid admin email or password.", "danger")
            
            return render_template('admin_login.html')
            
    except mysql.connector.Error as err:
        print(f"🔴 DEBUG: MySQL Error: {err}")
        flash(f"Database error: {err}", "danger")
        return render_template('admin_login.html')
    except Exception as e:
        print(f"🔴 DEBUG: Unexpected error: {e}")
        flash(f"An unexpected error occurred: {e}", "danger")
        return render_template('admin_login.html')
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()
    print(f"🟡 DEBUG: GET request to admin login page")
# -----------------------------
# Admin Panel (Protected)
# -----------------------------
@app.route('/admin-panel')
def admin_panel():
    print(f"\n{'='*70}")
    print(f"🟡 DEBUG: Admin panel accessed")
    
    # Check if admin is logged in
    if not session.get('is_admin') or not session.get('admin_id'):
        print("🔴 DEBUG: Admin not logged in, redirecting to login")
        flash("Please login as admin first.", "warning")
        return redirect(url_for('admin_login_page'))
    
    print(f"🟢 DEBUG: Admin logged in - {session.get('admin_name')}")
    
    db = get_db_connection()
    if not db:
        print("🔴 DEBUG: Database connection failed")
        flash("Database connection failed.", "danger")
        return render_template('admin_panel.html', 
                             complaints=[], 
                             resources=[], 
                             total_complaints=0, 
                             total_resources=0,
                             total_users=0,
                             admin_name=session.get('admin_name'))
    
    cursor = db.cursor(dictionary=True)
    
    try:
        # Get all data
        cursor.execute("SELECT * FROM complaints ORDER BY created_at DESC")
        complaints = cursor.fetchall()
        
        cursor.execute("SELECT * FROM resources ORDER BY created_at DESC")
        resources = cursor.fetchall()
        
        # Get user names for complaints
        for complaint in complaints:
            cursor.execute("SELECT name, email FROM users WHERE id = %s", (complaint['user_id'],))
            user = cursor.fetchone()
            if user:
                complaint['user_name'] = user['name']
                complaint['user_email'] = user['email']
            else:
                complaint['user_name'] = "Unknown User"
                complaint['user_email'] = "N/A"
        
        # Get user names for resources
        for resource in resources:
            cursor.execute("SELECT name, email FROM users WHERE id = %s", (resource['user_id'],))
            user = cursor.fetchone()
            if user:
                resource['user_name'] = user['name']
                resource['user_email'] = user['email']
            else:
                resource['user_name'] = "Unknown User"
                resource['user_email'] = "N/A"
        
        # Get counts
        cursor.execute("SELECT COUNT(*) as count FROM users")
        users_count = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM complaints")
        complaints_count = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM resources")
        resources_count = cursor.fetchone()['count']
        
        cursor.close()
        db.close()
        
        return render_template('admin_panel.html', 
                             complaints=complaints, 
                             resources=resources,
                             total_complaints=complaints_count,
                             total_resources=resources_count,
                             total_users=users_count,
                             admin_name=session.get('admin_name'),
                             now=datetime.now())
                             
    except Exception as e:
        print(f"🔴 DEBUG: Error: {e}")
        if cursor:
            cursor.close()
        if db:
            db.close()
        flash(f"An error occurred: {e}", "danger")
        return render_template('admin_panel.html', 
                             complaints=[], 
                             resources=[], 
                             total_complaints=0, 
                             total_resources=0,
                             total_users=0,
                             admin_name=session.get('admin_name'))


# -----------------------------
# Admin Logout
# -----------------------------
@app.route('/admin-logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_name', None)
    session.pop('admin_email', None)
    session.pop('is_admin', None)
    flash("You have been logged out from admin panel.", "info")
    return redirect(url_for('index'))


# -----------------------------
# Protect admin-only routes
# -----------------------------
def admin_required(f):
    """Decorator to ensure only admins can access certain routes"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('is_admin'):
            flash("Admin access required.", "danger")
            return redirect(url_for('admin_login_page'))
        return f(*args, **kwargs)
    return decorated_function


# -----------------------------
# Dashboard
# -----------------------------
# -----------------------------
# Dashboard - Updated with proper data loading
# -----------------------------
@app.route('/dashboard')
def dashboard():
    print(f"🟡 DEBUG: Dashboard accessed")
    print(f"🟡 DEBUG: Session data: {dict(session)}")
    
    # Check if user is logged in (not admin)
    if session.get('is_admin'):
        print(f"🔴 DEBUG: Admin trying to access student dashboard")
        flash("Admins cannot access student dashboard.", "warning")
        return redirect(url_for('admin_panel'))
    
    if 'user_id' not in session:
        print(f"🔴 DEBUG: No user_id in session, redirecting to login")
        flash("Please login first.", "warning")
        return redirect(url_for('login'))
    
    # Get user info and all data
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Get user info
        cursor.execute("SELECT id, name, email, created_at FROM users WHERE id = %s", (session['user_id'],))
        user = cursor.fetchone()
        
        if not user:
            print(f"🔴 DEBUG: User not found in database, clearing session")
            session.clear()
            flash("Session expired. Please login again.", "warning")
            return redirect(url_for('login'))
        
        # Get ALL complaints (not just recent 5)
        cursor.execute("""
            SELECT id, category, description, status, created_at 
            FROM complaints 
            WHERE user_id = %s 
            ORDER BY created_at DESC
        """, (session['user_id'],))
        all_complaints = cursor.fetchall()
        
        # Get ALL resource requests (not just recent 5)
        cursor.execute("""
            SELECT id, resource_name, reason, status, created_at 
            FROM resources 
            WHERE user_id = %s 
            ORDER BY created_at DESC
        """, (session['user_id'],))
        all_resources = cursor.fetchall()
        
        # Get recent ones for dashboard (last 5)
        recent_complaints = all_complaints[:5] if all_complaints else []
        recent_resources = all_resources[:5] if all_resources else []
        
        # Calculate statistics
        pending_complaints = len([c for c in all_complaints if c['status'] == 'Pending'])
        resolved_complaints = len([c for c in all_complaints if c['status'] == 'Resolved'])
        pending_resources = len([r for r in all_resources if r['status'] == 'Pending'])
        approved_resources = len([r for r in all_resources if r['status'] == 'Approved'])
        
        stats = {
            'total_complaints': len(all_complaints),
            'total_resources': len(all_resources),
            'pending_total': pending_complaints + pending_resources,
            'completed_total': resolved_complaints + approved_resources,
            'pending_complaints': pending_complaints,
            'resolved_complaints': resolved_complaints,
            'pending_resources': pending_resources,
            'approved_resources': approved_resources
        }
        
        cursor.close()
        db.close()
        
    except Exception as e:
        print(f"🔴 DEBUG: Error fetching data: {e}")
        import traceback
        traceback.print_exc()
        all_complaints = []
        all_resources = []
        recent_complaints = []
        recent_resources = []
        stats = {
            'total_complaints': 0,
            'total_resources': 0,
            'pending_total': 0,
            'completed_total': 0,
            'pending_complaints': 0,
            'resolved_complaints': 0,
            'pending_resources': 0,
            'approved_resources': 0
        }
    
    print(f"🟢 DEBUG: Rendering dashboard for user: {user['name']}")
    print(f"🟢 DEBUG: Stats: {stats}")
    
    return render_template('dashboard.html', 
                         name=user['name'],
                         email=user['email'],
                         user_id=user['id'],
                         created_at=user.get('created_at'),
                         all_complaints=all_complaints,
                         all_resources=all_resources,
                         recent_complaints=recent_complaints,
                         recent_resources=recent_resources,
                         stats=stats)
# -----------------------------
# Complaint Page (Fixed with Full Debugging)
# -----------------------------
@app.route('/complaint', methods=['GET', 'POST'])
def complaint():
    print(f"\n{'='*50}")
    print(f"🟡 DEBUG: Complaint route accessed")
    print(f"🟡 DEBUG: Request method: {request.method}")
    print(f"🟡 DEBUG: Session data: {dict(session)}")
    
    # Check if user is logged in
    if 'user_id' not in session:
        print("🔴 DEBUG: User not logged in, redirecting to login")
        flash("Please login first.", "warning")
        return redirect(url_for('login'))
    
    print(f"🟢 DEBUG: User logged in - ID: {session['user_id']}, Name: {session.get('user_name')}")
    
    if request.method == 'POST':
        print(f"🟡 DEBUG: POST request received for complaint submission")
        
        # Get form data
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()
        user_id = session['user_id']
        
        print(f"🟡 DEBUG: Form data received:")
        print(f"  Category: {category}")
        print(f"  Description: {description[:50]}..." if len(description) > 50 else f"  Description: {description}")
        print(f"  User ID: {user_id}")
        
        # Validate form data
        if not category:
            print("🔴 DEBUG: Category is empty")
            flash("Please select a category.", "danger")
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
        
        if not description:
            print("🔴 DEBUG: Description is empty")
            flash("Please enter a description.", "danger")
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
        
        if len(description) < 10:
            print("🔴 DEBUG: Description too short")
            flash("Please provide a detailed description (at least 10 characters).", "danger")
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
        
        # Database connection
        print(f"🟡 DEBUG: Connecting to database...")
        db = get_db_connection()
        if not db:
            print("🔴 DEBUG: Database connection failed")
            flash("Database connection failed. Please try again.", "danger")
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
        
        print("🟢 DEBUG: Database connected successfully")
        
        cursor = None
        try:
            cursor = db.cursor()
            
            # Insert complaint into database
            print(f"🟡 DEBUG: Inserting complaint into database...")
            sql = """
                INSERT INTO complaints (user_id, category, description, status) 
                VALUES (%s, %s, %s, 'Pending')
            """
            values = (user_id, category, description)
            
            print(f"🟡 DEBUG: Executing SQL: {sql}")
            print(f"🟡 DEBUG: With values: {values}")
            
            cursor.execute(sql, values)
            db.commit()
            
            complaint_id = cursor.lastrowid
            print(f"🟢 DEBUG: Complaint inserted successfully! Complaint ID: {complaint_id}")
            print(f"🟢 DEBUG: Rows affected: {cursor.rowcount}")
            
            flash("Complaint submitted successfully! We will review it soon.", "success")
            print("🟢 DEBUG: Redirecting to dashboard...")
            return redirect(url_for('dashboard'))
            
        except mysql.connector.Error as err:
            print(f"🔴 DEBUG: MySQL Error: {err}")
            print(f"🔴 DEBUG: Error code: {err.errno}")
            print(f"🔴 DEBUG: SQL state: {err.sqlstate}")
            
            db.rollback()
            
            if err.errno == 1146:  # Table doesn't exist
                flash("Complaints table not found. Please contact administrator.", "danger")
                print("🔴 DEBUG: Complaints table doesn't exist!")
            elif err.errno == 1452:  # Foreign key constraint fails
                flash("User not found. Please login again.", "danger")
                session.clear()
            else:
                flash(f"Failed to submit complaint: {err}", "danger")
            
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
            
        except Exception as e:
            print(f"🔴 DEBUG: Unexpected error: {type(e).__name__}: {e}")
            db.rollback()
            flash(f"An unexpected error occurred: {e}", "danger")
            return render_template('complaint.html', 
                                 category=category, 
                                 description=description)
        finally:
            if cursor:
                cursor.close()
                print("🟡 DEBUG: Cursor closed")
            if db and db.is_connected():
                db.close()
                print("🟡 DEBUG: Database connection closed")
    
    print(f"🟡 DEBUG: Rendering complaint form (GET request)")
    return render_template('complaint.html')

# -----------------------------
# Resource Request Page (Fixed with Full Debugging)
# -----------------------------
@app.route('/resources', methods=['GET', 'POST'])
def resources():
    print(f"\n{'='*60}")
    print(f"🟡 DEBUG: Resources route accessed")
    print(f"🟡 DEBUG: Request method: {request.method}")
    print(f"🟡 DEBUG: Session data: {dict(session)}")
    
    # Check if user is logged in
    if 'user_id' not in session:
        print("🔴 DEBUG: User not logged in, redirecting to login")
        flash("Please login first.", "warning")
        return redirect(url_for('login'))
    
    print(f"🟢 DEBUG: User logged in - ID: {session['user_id']}, Name: {session.get('user_name')}")
    
    if request.method == 'POST':
        print(f"🟡 DEBUG: POST request received for resource request")
        
        # Get form data
        resource_name = request.form.get('resource', '').strip()
        reason = request.form.get('reason', '').strip()
        user_id = session['user_id']
        
        print(f"🟡 DEBUG: Form data received:")
        print(f"  Resource: {resource_name}")
        print(f"  Reason: {reason[:50]}..." if len(reason) > 50 else f"  Reason: {reason}")
        print(f"  User ID: {user_id}")
        
        # Validate form data
        if not resource_name:
            print("🔴 DEBUG: Resource name is empty")
            flash("Please enter the resource name.", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        
        if not reason:
            print("🔴 DEBUG: Reason is empty")
            flash("Please enter the reason for requesting this resource.", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        
        if len(reason) < 10:
            print("🔴 DEBUG: Reason too short")
            flash("Please provide a detailed reason (at least 10 characters).", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        
        if len(resource_name) < 3:
            print("🔴 DEBUG: Resource name too short")
            flash("Resource name should be at least 3 characters.", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        
        # Database connection
        print(f"🟡 DEBUG: Connecting to database...")
        db = get_db_connection()
        if not db:
            print("🔴 DEBUG: Database connection failed")
            flash("Database connection failed. Please try again.", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        
        print("🟢 DEBUG: Database connected successfully")
        
        cursor = None
        try:
            cursor = db.cursor()
            
            # Insert resource request into database
            print(f"🟡 DEBUG: Inserting resource request into database...")
            sql = """
                INSERT INTO resources (user_id, resource_name, reason, status) 
                VALUES (%s, %s, %s, 'Pending')
            """
            values = (user_id, resource_name, reason)
            
            print(f"🟡 DEBUG: Executing SQL: {sql}")
            print(f"🟡 DEBUG: With values: {values}")
            
            cursor.execute(sql, values)
            db.commit()
            
            resource_id = cursor.lastrowid
            print(f"🟢 DEBUG: Resource request inserted successfully! Resource ID: {resource_id}")
            print(f"🟢 DEBUG: Rows affected: {cursor.rowcount}")
            
            flash("Resource request submitted successfully! We will review it soon.", "success")
            print("🟢 DEBUG: Redirecting to dashboard...")
            return redirect(url_for('dashboard'))
            
        except mysql.connector.Error as err:
            print(f"🔴 DEBUG: MySQL Error: {err}")
            print(f"🔴 DEBUG: Error code: {err.errno}")
            print(f"🔴 DEBUG: SQL state: {err.sqlstate}")
            
            db.rollback()
            
            if err.errno == 1146:  # Table doesn't exist
                flash("Resources table not found. Please contact administrator.", "danger")
                print("🔴 DEBUG: Resources table doesn't exist!")
            elif err.errno == 1452:  # Foreign key constraint fails
                flash("User not found. Please login again.", "danger")
                session.clear()
            else:
                flash(f"Failed to submit resource request: {err}", "danger")
            
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
            
        except Exception as e:
            print(f"🔴 DEBUG: Unexpected error: {type(e).__name__}: {e}")
            db.rollback()
            flash(f"An unexpected error occurred: {e}", "danger")
            return render_template('resources.html', 
                                 resource=resource_name, 
                                 reason=reason)
        finally:
            if cursor:
                cursor.close()
                print("🟡 DEBUG: Cursor closed")
            if db and db.is_connected():
                db.close()
                print("🟡 DEBUG: Database connection closed")
    
    print(f"🟡 DEBUG: Rendering resources form (GET request)")
    return render_template('resources.html')

# -----------------------------
# Admin Panel (Fixed with Full Debugging)
# -----------------------------
# -----------------------------
# Admin Panel (Simplified and Fixed)
# -----------------------------
@app.route('/admin')
def old_admin_redirect():
    """Redirect old admin route to new admin panel or login"""
    if session.get('is_admin'):
        return redirect(url_for('admin_panel'))
    else:
        return redirect(url_for('admin_login_page'))
        
        # -----------------------------
# Debug Database Route
# -----------------------------
@app.route('/debug-db')
def debug_db():
    """Debug route to check all database data"""
    db = get_db_connection()
    if not db:
        return {"error": "Database connection failed"}
    
    cursor = db.cursor(dictionary=True)
    result = {}
    
    try:
        # Get all users
        cursor.execute("SELECT id, name, email, created_at FROM users ORDER BY id")
        result['users'] = cursor.fetchall()
        
        # Get all complaints
        cursor.execute("SELECT * FROM complaints ORDER BY id")
        result['complaints'] = cursor.fetchall()
        
        # Get all resources
        cursor.execute("SELECT * FROM resources ORDER BY id")
        result['resources'] = cursor.fetchall()
        
        # Check table structures
        cursor.execute("DESCRIBE users")
        result['users_structure'] = cursor.fetchall()
        
        cursor.execute("DESCRIBE complaints")
        result['complaints_structure'] = cursor.fetchall()
        
        cursor.execute("DESCRIBE resources")
        result['resources_structure'] = cursor.fetchall()
        
        # Check counts
        cursor.execute("SELECT COUNT(*) as count FROM users")
        result['users_count'] = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM complaints")
        result['complaints_count'] = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM resources")
        result['resources_count'] = cursor.fetchone()['count']
        
    except mysql.connector.Error as err:
        result['error'] = str(err)
        result['error_code'] = err.errno
    finally:
        cursor.close()
        db.close()
    
    return result

# -----------------------------
# Add Sample Data Route
# -----------------------------
@app.route('/add-sample-data')
def add_sample_data():
    """Add sample data for testing"""
    db = get_db_connection()
    if not db:
        return "Database connection failed"
    
    cursor = db.cursor(dictionary=True)
    
    try:
        # Get a user ID
        cursor.execute("SELECT id FROM users LIMIT 1")
        user = cursor.fetchone()
        
        if not user:
            # Create a test user if none exists
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                ("Test User", "test@example.com", "password123")
            )
            db.commit()
            user_id = cursor.lastrowid
        else:
            user_id = user['id']
        
        # Add sample complaints
        sample_complaints = [
            ("Infrastructure", "Projector in Room 301 is not working properly. The image is blurry.", user_id),
            ("Academic", "Library closes too early at 8 PM.", user_id),
            ("Hostel", "Hot water supply in Hostel B is inconsistent.", user_id),
        ]
        
        for category, description, uid in sample_complaints:
            cursor.execute(
                "INSERT INTO complaints (user_id, category, description, status) VALUES (%s, %s, %s, 'Pending')",
                (uid, category, description)
            )
        
        # Add sample resource requests
        sample_resources = [
            ("Wireless Projector", "Need for final year project presentation.", user_id),
            ("Lab Equipment", "Need Arduino kits for IoT project.", user_id),
            ("Reference Books", "Need advanced Python programming books.", user_id),
        ]
        
        for resource, reason, uid in sample_resources:
            cursor.execute(
                "INSERT INTO resources (user_id, resource_name, reason, status) VALUES (%s, %s, %s, 'Pending')",
                (uid, resource, reason)
            )
        
        db.commit()
        
        return {
            "success": True,
            "message": "Added sample data successfully",
            "user_id": user_id,
            "complaints_added": len(sample_complaints),
            "resources_added": len(sample_resources)
        }
        
    except Exception as e:
        db.rollback()
        return {"success": False, "error": str(e)}
    finally:
        cursor.close()
        db.close()

# -----------------------------
# Fix Database Tables Route
# -----------------------------
@app.route('/fix-tables')
def fix_tables():
    """Create or fix database tables"""
    db = get_db_connection()
    if not db:
        return "Database connection failed"
    
    cursor = db.cursor()
    results = []
    
    try:
        # Create users table if not exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        results.append("Checked/Created users table")
        
        # Create complaints table if not exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                category VARCHAR(100) NOT NULL,
                description TEXT NOT NULL,
                status VARCHAR(50) DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                admin_notes TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        results.append("Checked/Created complaints table")
        
        # Create resources table if not exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS resources (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                resource_name VARCHAR(255) NOT NULL,
                reason TEXT NOT NULL,
                status VARCHAR(50) DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                admin_notes TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        results.append("Checked/Created resources table")
        
        cursor.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        id INT AUTO_INCREMENT PRIMARY KEY,
        admin_name VARCHAR(100) NOT NULL,
        admin_email VARCHAR(100) UNIQUE NOT NULL,
        admin_password VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")
        results.append("Checked/Created admins table")
        
        cursor.execute("""
    INSERT IGNORE INTO admins (admin_name, admin_email, admin_password) VALUES
    ('Hamza', 'hamza@gmail.com', '@hamza123'),
    ('Ameer', 'ameer@gmail.com', '@ameer123'),
    ('Huzaifa', 'huzaifa@gmail.com', '@huzaifa123')
""")
        results.append("Added default admin users")
        
        db.commit()
        
        return {
            "success": True,
            "message": "Tables checked/created successfully",
            "results": results
        }
        
    except Exception as e:
        db.rollback()
        return {"success": False, "error": str(e)}
    finally:
        cursor.close()
        db.close()


# -----------------------------
# Admin Actions (Update Status)
# -----------------------------
@app.route('/admin/update-status', methods=['POST'])
@admin_required
def admin_update_status():
    try:
        item_type = request.form.get('type')  # 'complaint' or 'resource'
        item_id = request.form.get('id')
        new_status = request.form.get('status')
        admin_notes = request.form.get('notes', '').strip()
        
        print(f"\n{'='*60}")
        print(f"🟡 DEBUG: Admin update status request")
        print(f"🟡 DEBUG: Type: {item_type}, ID: {item_id}, Status: {new_status}")
        
        if not all([item_type, item_id, new_status]):
            return {"success": False, "message": "Missing required fields"}
        
        db = get_db_connection()
        if not db:
            return {"success": False, "message": "Database connection failed"}
        
        cursor = db.cursor()
        
        if item_type == 'complaint':
            sql = """
                UPDATE complaints 
                SET status = %s, 
                    updated_at = NOW(),
                    admin_notes = %s
                WHERE id = %s
            """
            table_name = "complaints"
        elif item_type == 'resource':
            sql = """
                UPDATE resources 
                SET status = %s, 
                    updated_at = NOW(),
                    admin_notes = %s
                WHERE id = %s
            """
            table_name = "resources"
        else:
            return {"success": False, "message": "Invalid item type"}
        
        cursor.execute(sql, (new_status, admin_notes, item_id))
        db.commit()
        
        affected_rows = cursor.rowcount
        print(f"🟢 DEBUG: Updated {table_name} ID {item_id} to status '{new_status}'")
        print(f"🟢 DEBUG: Rows affected: {affected_rows}")
        
        cursor.close()
        db.close()
        
        return {
            "success": True, 
            "message": f"Status updated to '{new_status}'",
            "affected_rows": affected_rows
        }
        
    except Exception as e:
        print(f"🔴 DEBUG: Error updating status: {e}")
        return {"success": False, "message": f"Error: {str(e)}"}



# -----------------------------
# Logout
# -----------------------------
@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out successfully.", "info")
    return redirect(url_for('index'))

# -----------------------------
# Error Handlers
# -----------------------------
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500

# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    # Check if database tables exist
    if check_tables():
        print("✓ All database tables found")
    else:
        print("⚠ Warning: Some tables might be missing")
        print("Please ensure you have created the following tables:")
        print("1. users (id, name, email, password, created_at)")
        print("2. complaints (id, user_id, category, description, status, created_at)")
        print("3. resources (id, user_id, resource_name, reason, status, created_at)")
    
    app.run(debug=True, host='0.0.0.0', port=5000)