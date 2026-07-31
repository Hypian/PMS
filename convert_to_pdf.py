import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos

pdf_path = r"c:\Users\kagin\OneDrive\Desktop\My Projects\PMS\OrionCare_PMS_Documentation.pdf"

class PMSPDF(FPDF):
    def header(self):
        # Header banner styling
        self.set_fill_color(15, 23, 42) # Slate-900 color
        self.rect(0, 0, 210, 32, 'F')
        
        self.set_xy(15, 10)
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(255, 255, 255)
        self.cell(0, 0, 'OrionCare Patient Management System', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        self.set_xy(15, 18)
        self.set_font('Helvetica', '', 9)
        self.set_text_color(148, 163, 184) # Slate-400
        self.cell(0, 0, 'System Deployment & Operations Documentation', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(100, 116, 139) # Slate-500
        self.cell(0, 10, f'Page {self.page_no()}', new_x=XPos.RIGHT, new_y=YPos.TOP, align='R')
        self.set_x(15)
        self.cell(0, 10, 'Confidential - Internal Use Only', new_x=XPos.RIGHT, new_y=YPos.TOP, align='L')

# Initialize doc
pdf = PMSPDF(orientation='P', unit='mm', format='A4')
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()
pdf.set_left_margin(15)
pdf.set_right_margin(15)

# Style shortcuts
def add_title(text):
    pdf.ln(8)
    pdf.set_font('Helvetica', 'B', 15)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 8, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L')
    pdf.ln(2)

def add_subtitle(text):
    pdf.ln(4)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.set_text_color(37, 99, 235) # Blue-600
    pdf.cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L')
    pdf.ln(1)

def add_body(text):
    pdf.set_font('Helvetica', '', 9.5)
    pdf.set_text_color(51, 65, 85) # Slate-700
    pdf.multi_cell(0, 5, text)
    pdf.ln(1)

def add_code(text):
    pdf.set_font('Courier', '', 9)
    pdf.set_text_color(185, 28, 28) # Red-700
    pdf.multi_cell(0, 5, text)
    pdf.ln(1)

# Page 1 Content
add_title("1. System Overview & Architecture")
add_body(
    "OrionCare PMS is a modern, responsive web application designed for hospital and clinic patient tracking. "
    "The codebase has been refactored and integrated with Google Firebase, transforming it from a local-only "
    "application to a secure, cloud-enabled production platform.\n\n"
    "The stack is composed of:\n"
    "- HTML5, CSS3, and JavaScript on the client side.\n"
    "- Google Firebase Authentication for identity and user session management.\n"
    "- Cloud Firestore Database for NoSQL document storage and real-time database synchronization.\n"
    "- Firebase Hosting for secure, high-performance web delivery."
)

add_title("2. Key Operational Features")
add_body(
    "- Real-Time Synchronization: Patient records added by nurses immediately update across all other active screens.\n"
    "- Role-Based Access Control (RBAC):\n"
    "    * Nurses (Normal Users): Can log in, register new patients, and access/edit only the patients they registered.\n"
    "    * Administrators: Full access to the Dashboard, all patient records registered by all nurses, system statistics, and user management tools.\n"
    "- User Management Control: Administrators can approve, activate, deactivate, or delete user accounts at any time."
)

add_title("3. Core App Features & Capabilities")
add_body(
    "- Demographics & Intake Profiling: Capture patient details including name, date of birth, sex, phone numbers, and insurance classifications.\n"
    "- Clinical Parameters: Record clinical data such as cause of wound, wound healing status, days since injury, and GP consultation status.\n"
    "- Automatic Age & Date Tracking: Automatically calculates real-time age (years, months, and days format) based on the date of birth, and matches entries to clinical shifts (Day vs Night shifts).\n"
    "- Data Analytics Dashboard (Admin Only): Visualizes total patient count, fresh cases vs infected cases, insurance breakdowns, and daily record distributions."
)

pdf.add_page()

add_title("4. How Data is Kept (Data Retention & Storage)")
add_body(
    "1. Schema Structure: Data is kept as NoSQL documents inside Google Cloud Firestore Database. The records are saved across two main collections:\n"
    "    * 'users': Houses user profiles, access roles, and deactivation states.\n"
    "    * 'patients': Houses clinical check-in records containing demographics, timestamps, and patient owners.\n"
    "2. State Caching: For efficiency, when a user logs in, the app registers a real-time Firestore synchronization listener. A local in-memory cache variable holds the record collection so that rendering, searching, and filtering are instant."
)

add_title("5. Data Pulling Filters & Security Access")
add_body(
    "To ensure patient privacy, patient list queries are filtered dynamically on the client side depending on the logged-in user's role profile:\n\n"
    "- Administrator Mode: Returns the absolute list of patients. Admins can view and query patient files created by every nurse.\n"
    "- Nurse Mode (Normal User): Filters and returns only patients whose 'owner' attribute matches their registered username:\n"
)
add_code(
    "// Filter criteria for visible records:\n"
    "patients.filter(p => p.owner === currentUser.username);"
)
add_body(
    "- Search & Text Filters: Users can search for patients by name or ID in real-time, which runs instant text-matching routines against the local cache."
)

add_title("6. Future-Proof Integration & Migrations (Interim to Permanent)")
add_body(
    "Since OrionCare PMS is operating as an interim solution, it has been built using open standards (JSON document formatting) to ensure easy future integration into a permanent Hospital Information System (HIS) or Electronic Health Record (EHR) system. Integration can be done via three pathways:\n\n"
    "1. REST API Integration: Google Cloud Firestore includes native, secure REST API endpoints. A future permanent system can query patient records using simple HTTPS GET requests:\n"
)
add_code(
    "GET https://firestore.googleapis.com/v1/projects/orioncare-87557/databases/(default)/documents/patients"
)
add_body(
    "2. Standardized JSON Export: All data is saved as flat JSON documents. The system dashboard supports exporting these records directly into JSON or CSV spreadsheets, allowing them to be imported into any database (PostgreSQL, SQL Server, Oracle) without format translation.\n"
    "3. Cloud Functions Webhooks: You can configure Firebase Cloud Functions to listen to database writes. Anytime a nurse registers a patient, it can trigger a webhook forwarding the JSON payload to your new hospital system in real-time."
)

pdf.add_page()

add_title("7. Database Sustainability & Limits (Free Tier)")
add_body(
    "The application is deployed on the Firebase Spark (Free) Plan. Below is the capacity analysis for your hospital's operations (estimating 18 active nurses):"
)

# Table Header
pdf.set_font('Helvetica', 'B', 8.5)
pdf.set_fill_color(248, 250, 252) # Slate-50
pdf.set_text_color(15, 23, 42)
pdf.cell(48, 8, "Metric", 1, 0, 'L', True)
pdf.cell(50, 8, "Firebase Free Limit", 1, 0, 'L', True)
pdf.cell(82, 8, "Hospital Annual Consumption Est.", 1, 1, 'L', True)

# Table Rows
pdf.set_font('Helvetica', '', 8.5)
pdf.set_text_color(51, 65, 85)
pdf.cell(48, 8, "Database Storage", 1, 0, 'L')
pdf.cell(50, 8, "1 GB", 1, 0, 'L')
pdf.cell(82, 8, "~15-20 MB (~20,000 patients) (Less than 2%)", 1, 1, 'L')

pdf.cell(48, 8, "Daily Writes", 1, 0, 'L')
pdf.cell(50, 8, "20,000 documents / day", 1, 0, 'L')
pdf.cell(82, 8, "~200 - 500 writes / day (Less than 2.5%)", 1, 1, 'L')

pdf.cell(48, 8, "Daily Reads", 1, 0, 'L')
pdf.cell(50, 8, "50,000 documents / day", 1, 0, 'L')
pdf.cell(82, 8, "~2,000 - 5,000 reads / day (Less than 10%)", 1, 1, 'L')

pdf.cell(48, 8, "Data Retention", 1, 0, 'L')
pdf.cell(50, 8, "Permanent (No Expiration)", 1, 0, 'L')
pdf.cell(82, 8, "Retained indefinitely unless deleted", 1, 1, 'L')

pdf.ln(3)
add_body("Note: Based on this usage forecast, the hospital can run indefinitely on the free tier without incurring any charges.")

add_title("8. Security & Data Protection")
add_body(
    "1. SSL Encryption: Traffic is fully encrypted in transit using HTTPS (https://orioncare-87557.web.app).\n"
    "2. Database Access Rules: Database permissions block all unauthorized access. Only users authenticated with a valid login token can read or write data:\n"
)
add_code(
    "allow read, write: if request.auth != null;"
)

add_title("9. Staff Onboarding Guidelines")
add_subtitle("A. For Administrators")
add_body(
    "- Access Link: https://orioncare-87557.web.app\n"
    "- Default Admin Username: admin\n"
    "- Default Admin Password: Dmc@123\n"
    "- Action Required: Change the default password in the admin settings dashboard on first login."
)

add_subtitle("B. For Nurses (18 Staff Members)")
add_body(
    "1. Go to the Access Link: https://orioncare-87557.web.app\n"
    "2. Click 'Need an account? Create one' at the bottom.\n"
    "3. Fill in their name, email address (to use as username), and password.\n"
    "4. Click 'Create Account' and log in."
)

# Output PDF to output path
pdf.output(pdf_path)
print("PDF generated successfully with future integration strategy!")
