# Insurance CRM

A modern, high-performance, and visually stunning Customer Relationship Management (CRM) system tailored for insurance agents and administrators. Built with a premium deep-dark, glassmorphic user interface, the system manages campaigns, agents, clients, and profiles in a responsive and secure environment.

---

## ✦ Features

### Admin Panel
* **Dashboard Overview:** Key statistics and graphical layouts showing CRM usage.
* **Agent Management:** Add, edit, delete, and list agents with secure password management.
* **Campaign Management:** Initiate campaigns, assign agents to campaigns, upload banners, and track timelines.
* **Client Overview:** Comprehensive view of clients assigned to each campaign or agent.

### Agent Panel
* **Assigned Campaigns:** Clean interface for agents to view campaigns they have been assigned to.
* **Client Management:** Register new clients, edit existing client records, and view lists of clients under each campaign.
* **Profile Management:** View agent details, update contact numbers, upload profile photos, and change passwords securely.

### Premium Design System
* **Deep Dark Palette:** Curated `#090d16` (background) and `#0f172a` (cards/nav) theme.
* **Harmonious Accents:** Indigo theme accents for administrators and teal accents for agents.
* **Glassmorphism UI:** Blurred backdrop filters, thin borders, and glowing button highlights.
* **Responsive Layouts:** Sidebar menus and top navigation bars designed to collapse seamlessly for mobile device usage.

---

## 🛠️ Technology Stack
* **Backend Framework:** Django 6.0.5 (Python)
* **Database:** MySQL
* **Frontend:** Bootstrap 4.6.2, Vanilla CSS (Glassmorphic theme), jQuery
* **Typography:** Cabinet Grotesk (headings) and Plus Jakarta Sans (body)
* **Configuration:** `django-environ` (Environment-specific variables)
* **Media Handling:** `Pillow` (agent avatars and campaign banner uploads)

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have the following installed on your machine:
* Python (v3.10 or higher)
* MySQL Server
* Git

### 2. Clone the Repository
```bash
git clone <repository-url>
cd "Insurance CRM"
```

### 3. Create & Activate Virtual Environment
```bash
python -m venv env
# On Windows:
env\Scripts\activate
# On macOS/Linux:
source env/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Environment Variables Setup
Create a `.env` file in the `Insurance_CRM` project directory (where `manage.py` is located) by copying `.env.example`:
```bash
cp Insurance_CRM/.env.example Insurance_CRM/.env
```
Open `Insurance_CRM/.env` and update the following settings to match your local setup:
* `DATABASE_NAME`: Name of your MySQL database.
* `DATABASE_USER`: MySQL username (e.g., `root`).
* `DATABASE_PASSWORD`: MySQL password.
* `DATABASE_HOST`: MySQL host (e.g., `localhost`).
* `DATABASE_PORT`: MySQL port (e.g., `3306`).
* `EMAIL_HOST_USER` & `EMAIL_HOST_PASSWORD`: SMTP email credentials for password resets.

### 6. Run Migrations
```bash
python Insurance_CRM/manage.py migrate
```

### 7. Run the Server
```bash
python Insurance_CRM/manage.py runserver
```
The CRM will be accessible locally at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

---

## 🔒 Security & Configuration
* **Environment Separation:** Secret keys, database access parameters, and debug flags are loaded directly from `.env` to prevent credential leaks.
* **Authentication Controls:** Route-level decorator checks (`@login_required`) enforce staff/agent separation.
* **Form Validation:** Server-side regex and client-side AJAX validation ensure unique email, phone, Aadhaar, and PAN entries.

---

