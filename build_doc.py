import os

output_file = r"C:\Users\Subhash N\.gemini\antigravity-ide\brain\44eed8c5-8cbc-4227-bb2f-c2da893b5537\VSMS_Submission.md"
project_dir = r"c:\Users\Subhash N\OneDrive\Attachments\Desktop\DBMS_PROJ"

files_to_include = [
    ("2. requirements.txt", "requirements.txt", "text"),
    ("3. config.py", "config.py", "python"),
    ("4. schema.sql", "schema.sql", "sql"),
    ("5. app.py", "app.py", "python"),
    ("5a. utils.py", "utils.py", "python"),
    ("6. routes/auth.py", "routes/auth.py", "python"),
    ("7. routes/customers.py", "routes/customers.py", "python"),
    ("8. routes/vehicles.py", "routes/vehicles.py", "python"),
    ("9. routes/services.py", "routes/services.py", "python"),
    ("10. routes/mechanics.py", "routes/mechanics.py", "python"),
    ("11. routes/parts.py", "routes/parts.py", "python"),
    ("12. routes/bills.py", "routes/bills.py", "python"),
    ("13. templates/base.html", "templates/base.html", "html"),
    ("14. templates/login.html", "templates/login.html", "html"),
    ("15. templates/dashboard.html", "templates/dashboard.html", "html"),
    ("16. templates/customers/list.html", "templates/customers/list.html", "html"),
    ("17. templates/customers/form.html", "templates/customers/form.html", "html"),
    ("18. templates/vehicles/list.html", "templates/vehicles/list.html", "html"),
    ("19. templates/vehicles/form.html", "templates/vehicles/form.html", "html"),
    ("20. templates/services/list.html", "templates/services/list.html", "html"),
    ("21. templates/services/form.html", "templates/services/form.html", "html"),
    ("22. templates/mechanics/list.html", "templates/mechanics/list.html", "html"),
    ("23. templates/mechanics/form.html", "templates/mechanics/form.html", "html"),
    ("24. templates/parts/list.html", "templates/parts/list.html", "html"),
    ("25. templates/parts/form.html", "templates/parts/form.html", "html"),
    ("26. templates/parts/use_part.html", "templates/parts/use_part.html", "html"),
    ("27. templates/bills/list.html", "templates/bills/list.html", "html"),
    ("28. templates/bills/view.html", "templates/bills/view.html", "html"),
    ("29. static/css/style.css", "static/css/style.css", "css"),
    ("30. static/js/main.js", "static/js/main.js", "javascript"),
    ("31. README.md", "README.md", "markdown"),
]

text_sections = """
---
## 1. FOLDER STRUCTURE
```text
DBMS_PROJ/
│
├── app.py
├── config.py
├── requirements.txt
├── schema.sql
├── utils.py
├── README.md
│
├── routes/
│   ├── auth.py
│   ├── bills.py
│   ├── customers.py
│   ├── mechanics.py
│   ├── parts.py
│   ├── services.py
│   └── vehicles.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── login.html
    ├── bills/
    │   ├── list.html
    │   └── view.html
    ├── customers/
    │   ├── form.html
    │   └── list.html
    ├── mechanics/
    │   ├── form.html
    │   └── list.html
    ├── parts/
    │   ├── form.html
    │   ├── list.html
    │   └── use_part.html
    ├── services/
    │   ├── form.html
    │   └── list.html
    └── vehicles/
        ├── form.html
        └── list.html
```

{code_blocks}

---
## 26. ER Diagram Description
```text
Entities and Attributes:
1. Admin: admin_id (PK), username, password_hash
2. Customers: customer_id (PK), first_name, last_name, phone, email, address, created_at
3. Vehicles: vehicle_id (PK), make, model, year, license_plate
4. Mechanics: mechanic_id (PK), first_name, last_name, phone, status
5. SpareParts: part_id (PK), part_name, description, price, quantity_in_stock
6. ServiceRequests: request_id (PK), description, request_date, status
7. Bills: bill_id (PK), labor_cost, parts_cost, total_amount, payment_status, bill_date

Relationships:
- A Customer 'OWNS' multiple Vehicles (1:N).
- A Vehicle 'HAS' multiple ServiceRequests (1:N).
- A Customer 'MAKES' multiple ServiceRequests (1:N).
- A ServiceRequest 'IS ASSIGNED TO' one or more Mechanics via ServiceAssignments (M:N).
- A ServiceRequest 'USES' multiple SpareParts via PartsUsed (M:N).
- A ServiceRequest 'GENERATES' exactly one Bill (1:1).
```

---
## 27. Relational Schema
```text
Admin (admin_id PK, username, password_hash)
Customers (customer_id PK, first_name, last_name, phone, email, address, created_at)
Vehicles (vehicle_id PK, customer_id FK -> Customers.customer_id, make, model, year, license_plate)
Mechanics (mechanic_id PK, first_name, last_name, phone, status)
SpareParts (part_id PK, part_name, description, price, quantity_in_stock)
ServiceRequests (request_id PK, vehicle_id FK -> Vehicles.vehicle_id, customer_id FK -> Customers.customer_id, description, request_date, status)
ServiceAssignments (assignment_id PK, request_id FK -> ServiceRequests.request_id, mechanic_id FK -> Mechanics.mechanic_id, assigned_date)
PartsUsed (usage_id PK, request_id FK -> ServiceRequests.request_id, part_id FK -> SpareParts.part_id, quantity)
Bills (bill_id PK, request_id FK -> ServiceRequests.request_id UNIQUE, labor_cost, parts_cost, total_amount, payment_status, bill_date)
```

---
## 28. 5 Example JOIN Queries
```sql
-- 1. Retrieve all vehicles with their owner's names
SELECT v.license_plate, v.make, v.model, c.first_name, c.last_name
FROM Vehicles v
JOIN Customers c ON v.customer_id = c.customer_id;

-- 2. View full details of a specific service request including mechanic assigned
SELECT sr.description, sr.status, m.first_name AS mechanic_name
FROM ServiceRequests sr
LEFT JOIN ServiceAssignments sa ON sr.request_id = sa.request_id
LEFT JOIN Mechanics m ON sa.mechanic_id = m.mechanic_id;

-- 3. Calculate total cost of parts used in a specific service request
SELECT pu.request_id, SUM(pu.quantity * sp.price) AS total_parts_cost
FROM PartsUsed pu
JOIN SpareParts sp ON pu.part_id = sp.part_id
GROUP BY pu.request_id;

-- 4. Get the billing details along with customer and vehicle info
SELECT b.bill_id, b.total_amount, b.payment_status, c.first_name, v.license_plate
FROM Bills b
JOIN ServiceRequests sr ON b.request_id = sr.request_id
JOIN Customers c ON sr.customer_id = c.customer_id
JOIN Vehicles v ON sr.vehicle_id = v.vehicle_id;

-- 5. Find which parts were used on a specific customer's vehicles
SELECT c.first_name, sp.part_name, pu.quantity
FROM Customers c
JOIN Vehicles v ON c.customer_id = v.customer_id
JOIN ServiceRequests sr ON v.vehicle_id = sr.vehicle_id
JOIN PartsUsed pu ON sr.request_id = pu.request_id
JOIN SpareParts sp ON pu.part_id = sp.part_id;
```

---
## 29. 3 Example Aggregate Queries
```sql
-- 1. Find the total number of vehicles registered per customer
SELECT customer_id, COUNT(*) AS number_of_vehicles
FROM Vehicles
GROUP BY customer_id;

-- 2. Calculate the total revenue from 'Paid' bills
SELECT SUM(total_amount) AS total_revenue
FROM Bills
WHERE payment_status = 'Paid';

-- 3. Find the total quantity of parts used per service request, having more than 2 items
SELECT request_id, SUM(quantity) AS total_items_used
FROM PartsUsed
GROUP BY request_id
HAVING total_items_used > 2;
```

---
## 30. 10 Viva Questions and Answers
```text
Q1. Why did you choose MySQL for this project?
A1. MySQL is a robust, open-source relational database that perfectly handles structured data, relationships, and ACID properties necessary for a garage management system.

Q2. What is the purpose of the ON DELETE CASCADE constraint used in your schema?
A2. It ensures referential integrity. For example, if a Customer is deleted, all their Vehicles and ServiceRequests are automatically deleted, preventing orphaned records.

Q3. How is the inventory stock updated when a part is used?
A3. A MySQL TRIGGER named 'reduce_stock_on_use' is implemented. It fires AFTER INSERT on the 'PartsUsed' table and automatically decrements the 'quantity_in_stock' in the 'SpareParts' table.

Q4. Why use a Blueprint in Flask?
A4. Blueprints allow us to modularize the Flask application. Instead of having all routes in one giant app.py file, we logically separate routes like /customers, /vehicles, and /services into their own files.

Q5. How do you prevent SQL Injection in your application?
A5. All SQL queries use parameterized statements (e.g., cursor.execute("...", (val,))). This separates the SQL logic from the user input, neutralizing injection attempts.

Q6. Explain the 1:1 relationship in your database.
A6. The Bills table has a 1:1 relationship with the ServiceRequests table. Each Service Request can have exactly one Bill, enforced by the UNIQUE constraint on the request_id in the Bills table.

Q7. How does the application handle user sessions?
A7. We use Flask's session object. Upon successful login, session['logged_in'] is set to True. A custom @login_required decorator checks this variable before allowing access to secure routes.

Q8. What happens if a mechanic is assigned to a service?
A8. When assigned, the mechanic's status in the Mechanics table is updated to 'Busy', and a record is added to the ServiceAssignments table.

Q9. Is your database normalized?
A9. Yes, it is in 3NF. There are no repeating groups, partial dependencies, or transitive dependencies. For example, Customer details are stored independently from Vehicles, and Parts are separated from PartsUsed.

Q10. What are Jinja2 templates?
A10. Jinja2 is the templating engine for Flask. It allows us to write HTML with Python-like logic (loops, if-statements, template inheritance via {% extends %}) to dynamically render data fetched from the database.
```

---
## 31. Project Report Sections
```markdown
# Introduction
The Vehicle Service Management System (VSMS) is a web-based database application designed to streamline the operations of an automobile repair workshop. It digitizes the manual process of recording customer details, managing vehicle service histories, assigning mechanics, and generating bills.

# Objectives
1. To provide a centralized repository for customer and vehicle information.
2. To efficiently track the status of service requests (Pending, In Progress, Completed).
3. To manage mechanic assignments and their real-time availability.
4. To maintain an automated spare parts inventory system using database triggers.
5. To automatically calculate labor and parts costs and generate invoices.

# Modules Description
- **Authentication Module:** Secures the system, allowing only authorized administrators to access data.
- **Customer & Vehicle Management:** Allows the garage to add, edit, search, and delete client profiles and their associated cars.
- **Service Request Module:** The core module where repairs are logged, mechanics are assigned, and the repair status is tracked.
- **Inventory Module:** Manages the garage's spare parts. It alerts on low stock and automatically reduces quantities when parts are consumed in a service.
- **Billing Module:** Automatically computes total costs based on parts used and flat labor rates, and manages payment statuses.

# Technology Stack
- **Database:** MySQL Server
- **Backend Logic:** Python 3 with Flask Framework
- **Database Connector:** mysql-connector-python
- **Frontend Presentation:** HTML5, Vanilla CSS3 (Custom Design System), Vanilla JavaScript
- **Templating:** Jinja2

# Limitations
1. Single Role System: Currently, there is only an Admin role. Mechanics cannot log in independently to view their tasks.
2. Hardcoded Labor Cost: The labor cost is a default flat rate rather than being dynamically calculated by mechanic hours.
3. No Online Payment Gateway: The system only records 'Paid' or 'Unpaid' statuses manually; it does not process real money transactions.

# Future Enhancements
1. **Multi-User Roles:** Implement roles for Mechanics (to update job status) and Customers (to book appointments and view bill history online).
2. **Automated Email/SMS:** Integrate APIs to notify customers when their vehicle service is completed or when a bill is generated.
3. **Advanced Analytics:** Generate graphical reports for monthly revenue, mechanic performance, and most commonly used spare parts.
4. **Dynamic Labor Calculation:** Introduce a time-tracking module to calculate labor costs based on hourly rates of individual mechanics.

# Conclusion
The VSMS successfully demonstrates the practical application of Database Management System concepts. By integrating a normalized MySQL database with a modern Python web framework, the project solves real-world garage management issues. The implementation of JOINs, Aggregate functions, and Database Triggers showcases a robust and automated backend capable of ensuring data integrity and efficient workshop administration.
```
"""

code_blocks = ""
for title, filename, lang in files_to_include:
    # Some numbers in the prompt might not match the list exactly, so we just use the title provided in the list
    code_blocks += f"---" + "\n"
    code_blocks += f"## {title}" + "\n"
    code_blocks += f"```{lang}\n"
    
    filepath = os.path.join(project_dir, filename)
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            code_blocks += f.read()
    else:
        code_blocks += f"// File {filename} not found."
    
    code_blocks += "\n```\n\n"

final_content = text_sections.replace("{code_blocks}", code_blocks)

os.makedirs(os.path.dirname(output_file), exist_ok=True)
with open(output_file, "w", encoding="utf-8") as f:
    f.write(final_content)

print(f"Successfully created {output_file}")
