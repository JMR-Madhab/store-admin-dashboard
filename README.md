# 🛒 Store Admin Dashboard (MPA)

A lightweight, high-performance Multi-Page Application (MPA) built for store administrators to manage profiles, track store status, and authenticate securely. This backend layer is built on a modular design pattern, making it fully ready for future Model Context Protocol (MCP) integrations to hook up AI agents.

## 🌐 Live Working Model
🔗 **Deploy Link:** [https://store-admin-dashboard.onrender.com](https://store-admin-dashboard.onrender.com)  
*(Note: As it is hosted on a free cloud instance, the server might take around 40–50 seconds to spin up on your first visit).*

---

## 🛠️ Tech Stack & Architecture

- **Backend Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, high-performance Python framework).
- **Database Layer:** SQLite (Local instance for prototype phase) abstractly managed via **SQLAlchemy ORM**. Swappable to MySQL/PostgreSQL in seconds by updating the connection URI.
- **Template Engine:** **Jinja2** for modular, DRY layout structural inheritance (Multi-Page setup).
- **UI Styling:** Responsive utility-first design utilizing **Tailwind CSS**.

---

## 📂 Project Structure

```text
store-admin-dashboard/
│
├── database.py         # SQLAlchemy configuration, ORM models, and local DB generation
├── main.py             # Core FastAPI routes, form inputs handling, and business logic
├── requirements.txt    # Production dependency pinpoints
├── .gitignore          # Cloud deployment environmental filter
└── templates/          # Jinja2 HTML UI Layout templates
    ├── base.html       # Master global skeleton layout file
    ├── landing.html    # Core homepage intro UI
    ├── login.html      # Secure admin login dashboard interface 
    ├── register.html   # Account onboarding creation form
    └── profile.html    # Dynamic personalized authenticated console panel
