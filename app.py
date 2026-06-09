from flask import Flask, g, render_template, session, redirect, url_for, flash
import mysql.connector
from config import Config
from utils import get_db, login_required

app = Flask(__name__)
app.config.from_object(Config)

@app.teardown_appcontext
def close_db(error):
    """Closes the database connection at the end of the request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

# Blueprint imports
from routes.auth import auth_bp
from routes.customers import customers_bp
from routes.vehicles import vehicles_bp
from routes.services import services_bp
from routes.mechanics import mechanics_bp
from routes.parts import parts_bp
from routes.bills import bills_bp

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(customers_bp)
app.register_blueprint(vehicles_bp)
app.register_blueprint(services_bp)
app.register_blueprint(mechanics_bp)
app.register_blueprint(parts_bp)
app.register_blueprint(bills_bp)

@app.route('/')
@login_required
def dashboard():
    """Dashboard route executing aggregate queries"""
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # 1. Total Customers
    cursor.execute("SELECT COUNT(*) AS total_customers FROM Customers")
    total_customers = cursor.fetchone()['total_customers']
    
    # 2. Total Vehicles
    cursor.execute("SELECT COUNT(*) AS total_vehicles FROM Vehicles")
    total_vehicles = cursor.fetchone()['total_vehicles']
    
    # 3. Pending Services
    cursor.execute("SELECT COUNT(*) AS pending_services FROM ServiceRequests WHERE status = 'Pending'")
    pending_services = cursor.fetchone()['pending_services']
    
    # 4. Total Revenue from Paid Bills
    cursor.execute("SELECT SUM(total_amount) AS total_revenue FROM Bills WHERE payment_status = 'Paid'")
    revenue_res = cursor.fetchone()['total_revenue']
    total_revenue = revenue_res if revenue_res else 0.00
    
    cursor.close()
    return render_template('dashboard.html', 
                           total_customers=total_customers,
                           total_vehicles=total_vehicles,
                           pending_services=pending_services,
                           total_revenue=total_revenue)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
