# Vehicle Service Management System (VSMS)

## Project Description
VSMS is a web-based application built for managing an automobile service center. It handles Customers, Vehicles, Service Requests, Mechanic Assignments, Spare Parts Inventory, and Billing. The system uses a MySQL relational database to ensure data integrity and track all garage operations securely.

## Module Overview
1. **Authentication:** Secure Admin login with session management.
2. **Customers & Vehicles:** CRUD operations to manage clients and their cars.
3. **Service Management:** Tracking service requests from Pending -> In Progress -> Completed.
4. **Mechanics:** Managing mechanic availability.
5. **Inventory:** Tracking spare parts stock with automated Triggers for stock reduction upon usage.
6. **Billing:** Auto-generating invoices calculating labor and parts costs.

## Technology Stack
- **Backend:** Python (Flask)
- **Database:** MySQL (mysql-connector-python)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Jinja2 Templates

## How to Run
1. Create a MySQL database and run the `schema.sql` file.
   ```sql
   source schema.sql;
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Update `config.py` with your MySQL credentials if they differ from default (root/root).
4. Run the application:
   ```bash
   python app.py
   ```
5. Open your browser and go to `http://127.0.0.1:5000`
6. **Login:** `admin` / `admin123`
