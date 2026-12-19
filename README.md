# 🚀 WebDev Repository

> A comprehensive collection of web development projects featuring data visualization, project management, and interactive web applications built with Python, FastAPI, Django, and modern web technologies.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Projects](#projects)
- [Technologies](#technologies)
- [Installation & Setup](#installation--setup)
- [Project Details](#project-details)
- [Structure](#structure)
- [Quick Start](#quick-start)
- [Contributing](#contributing)
- [Author](#author)

---

## 🎯 Overview

This repository contains a collection of web development projects demonstrating various technologies and architectural patterns. From data visualization dashboards to project management systems, each project showcases different aspects of modern web development.

**Key Focus Areas:**
- 📊 Data Visualization & Analytics
- 🔐 User Authentication & Session Management
- 📈 Dashboard Development
- 🗂️ Project Management Systems
- 🎨 Frontend Design & Styling

---

## 📁 Projects

### 1. 📊 **FirstWebViaStreamlit** - Interactive Data Dashboard
**Type:** Streamlit Web Application  
**Purpose:** Interactive dashboard for data visualization and analysis  
**Technologies:** Python, Streamlit, Pandas, Matplotlib, Seaborn

```bash
# Run the dashboard
python -m streamlit run FirstWebViaStreamlit.py
```

**Features:**
- Real-time data visualization
- Interactive charts and plots
- Dynamic user inputs via sidebar
- Random data generation and analysis
- PowerBI-style dashboard

---

### 2. 💰 **WebPageFinancialDashboard** - Financial Analytics
**Type:** HTML/CSS Web Page  
**Purpose:** Financial data visualization and dashboard  
**Technologies:** HTML5, CSS3, JavaScript

```bash
# Open in browser
open WebPageFinancialDashboard/main.html
```

**Features:**
- Financial metrics display
- Responsive design
- Interactive elements
- Real-time data presentation

---

### 3. 👤 **RetratoComFoto** - Portrait Photo Frame Display
**Type:** HTML/CSS Web Page  
**Purpose:** Showcase circular portrait photo with decorative frame  
**Technologies:** HTML5, CSS3

```bash
# Open in browser
open RetratoComFoto/RetratoComFoto.html
```

**Features:**
- Circular photo display with frame
- CSS border-radius styling
- Responsive layout
- Professional portrait presentation

---

### 4. 🤝 **SkillConnect** - FastAPI User Management System
**Type:** FastAPI Backend Application  
**Purpose:** User authentication and appointment scheduling system  
**Technologies:** Python, FastAPI, Jinja2, SQLite, Starlette

```bash
# Install dependencies
pip install fastapi uvicorn nest-asyncio jinja2 starlette

# Run the server
python SkillConnect/main.py
```

**Features:**
- User registration & login
- Session management
- Appointment scheduling
- Jinja2 templating
- SQLite database integration
- JSON API responses

**Endpoints:**
- `GET /` - Landing page
- `GET /register` - Registration form
- `POST /register` - Register new user
- `GET /login` - Login page
- `POST /login` - User authentication
- `GET /dashboard` - User dashboard
- `POST /submit_appointment` - Schedule appointment
- `GET /logout` - User logout

---

### 5. 🎓 **Project RACI** - Project Management System
**Type:** Python NiceGUI Application  
**Purpose:** Complete project management using RACI matrix methodology  
**Technologies:** Python, NiceGUI, SQLite, Repository Pattern

```bash
# Navigate to project
cd project_raci

# Install dependencies
pip install -r requirements.txt

# Open database
sqlite3 database.db

# Run application
python main.py
```

**Features:**
- Project lifecycle management
- Activity planning and tracking
- RACI matrix implementation
- Task dependencies
- Resource allocation
- Status tracking
- Duration planning
- Responsive NiceGUI interface

**Core Concepts:**
- **Projeto (Project):** Main initiative or business demand
- **Etapa (Stage):** Groups of related activities
- **Atividade (Activity):** Specific tasks
- **RACI Matrix:**
  - **R** - Responsible (Executor)
  - **A** - Accountable (Final responsible)
  - **C** - Consulted (Involved in execution)
  - **I** - Informed (Kept updated)

**Database Entities:**
```
tb_projeto, tb_atividade, tb_etapa, tb_area, 
tb_business_unit, tb_responsavel, tb_status, 
tb_legenda_raci, tb_alocacao, tb_dependencias, tb_duracao
```

---

### 6. 🏢 **Project Manager Django** - Django Project Management
**Type:** Django Web Application  
**Purpose:** Web-based project management system  
**Technologies:** Python, Django, SQLite

```bash
# Navigate to project
cd project_manager_django

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

**Features:**
- Project dashboard
- Multi-app architecture (accounts, dashboard, projetos)
- User authentication
- Project tracking
- Static files handling
- Admin interface

---

## 🛠️ Technologies Stack

### Backend
- **Python 3.12** - Primary language
- **FastAPI** - Modern async web framework
- **Django** - Full-stack web framework
- **NiceGUI** - Python UI framework
- **Streamlit** - Data app framework

### Frontend
- **HTML5** - Markup language
- **CSS3** - Styling & animations
- **JavaScript** - Interactivity
- **Jinja2** - Template engine

### Database
- **SQLite** - Lightweight SQL database

### Key Dependencies
- FastAPI & Uvicorn (web servers)
- Pandas & NumPy (data processing)
- Matplotlib & Seaborn (data visualization)
- Plotly (interactive charts)
- PyTorch (machine learning)
- Scikit-learn (ML algorithms)

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- pip or conda
- Git

### Clone Repository
```bash
git clone https://github.com/PedroFrey/WebDev.git
cd WebDev
```

### Global Dependencies
```bash
# Install root requirements
pip install -r requirements.txt
```

### Project-Specific Setup

**For Streamlit Dashboard:**
```bash
python -m streamlit run FirstWebViaStreamlit.py
```

**For SkillConnect (FastAPI):**
```bash
pip install fastapi uvicorn nest-asyncio
python SkillConnect/main.py
```

**For Project RACI:**
```bash
cd project_raci
pip install -r requirements.txt
python main.py
```

**For Project Manager Django:**
```bash
cd project_manager_django
pip install -r requirements.txt
python manage.py runserver
```

**For HTML Projects:**
- Simply open `.html` files in your web browser

---

## 📂 Project Structure

```
WebDev/
│
├── FirstWebViaStreamlit.py          # Streamlit dashboard application
│
├── WebPageFinancialDashboard/       # Financial dashboard
│   └── main.html
│
├── RetratoComFoto/                  # Photo frame display
│   └── RetratoComFoto.html
│
├── SkillConnect/                    # FastAPI user management
│   ├── main.py
│   ├── __init__.py
│   └── templates/
│       ├── landing.html
│       ├── login.html
│       ├── register.html
│       └── dashboard.html
│
├── project_raci/                    # RACI project management
│   ├── main.py
│   ├── db.py
│   ├── crud.py
│   ├── config.py
│   ├── database.db
│   ├── components/
│   │   ├── crud_template.py
│   │   ├── layout.py
│   │   └── menu.py
│   ├── repositories/
│   │   ├── projeto_repository.py
│   │   ├── atividade_repository.py
│   │   ├── alocacao_repository.py
│   │   └── ...
│   ├── telas/
│   │   ├── projetos.py
│   │   ├── atividades.py
│   │   ├── dependencias.py
│   │   └── ...
│   └── sql/
│       ├── create_tables.sql
│       └── seed_*.sql
│
├── project_manager_django/          # Django project management
│   ├── manage.py
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── accounts/
│   ├── dashboard/
│   ├── projetos/
│   ├── templates/
│   ├── static/
│   └── db.sqlite3
│
├── .vscode/                         # VS Code configuration
├── requirements.txt                 # Global dependencies
└── README.md                        # This file
```

---

## 🚀 Quick Start

### Option 1: Run Streamlit Dashboard
```bash
python -m streamlit run FirstWebViaStreamlit.py
# Opens at http://localhost:8501
```

### Option 2: Run SkillConnect FastAPI
```bash
python SkillConnect/main.py
# Server at http://localhost:8000
```

### Option 3: Run Project RACI
```bash
cd project_raci
python main.py
```

### Option 4: Run Django Project Manager
```bash
cd project_manager_django
python manage.py runserver
# Server at http://localhost:8000
```

### Option 5: View Static Pages
- Open `RetratoComFoto/RetratoComFoto.html` in browser
- Open `WebPageFinancialDashboard/main.html` in browser

---

## 🔧 Development Workflow

### VS Code Tips
```
# Collapse all functions quickly
Ctrl + K, Ctrl + 0
```

### Generate Project Context
```bash
# Extract all Python and SQL files for analysis
find . -type f \( -name "*.py" -o -name "*.sql" \) -exec sh -c '
echo "\n=== $1 ===\n"
cat "$1"
' _ {} \; > contexto_projeto.txt
```

### Database Access
```bash
# Open SQLite database
sqlite3 project_raci/database.db

# View tables
.tables

# View schema
.schema tb_projeto

# Query data
SELECT * FROM tb_projeto;
```

---

## 📊 Database Schema (Project RACI)

**Main Tables:**
- `tb_projeto` - Projects
- `tb_atividade` - Activities
- `tb_etapa` - Project stages
- `tb_area` - Business areas
- `tb_responsavel` - Responsible parties
- `tb_status` - Status definitions
- `tb_dependencias` - Activity dependencies
- `tb_duracao` - Activity duration planning
- `tb_alocacao` - Resource allocation
- `tb_legenda_raci` - RACI matrix definitions

---

## 🎓 Key Architectural Patterns

### Repository Pattern (Project RACI)
```
UI Layer (telas/) → Business Layer (crud.py) → Data Layer (repositories/) → Database (SQLite)
```

### CRUD Template
Reusable component for standardized Create, Read, Update, Delete operations with:
- Global search
- Pagination
- Record selection
- Consistent UI

### FastAPI with Sessions (SkillConnect)
- Middleware-based session management
- SQLite persistence
- Request/Response models
- Jinja2 templating

---

## ✨ Future Enhancements

**Project RACI - Planned Features:**
- 📊 Gantt chart visualization
- 🛤️ Critical Path Method (CPM)
- 📥 Excel/PDF export
- 📈 Executive dashboard
- 🎨 Drag-and-drop dependencies
- ⚠️ Delay alerts
- 📊 Power BI integration

---

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 👨‍💻 Author

**Pedro Frey**  
GitHub: [@PedroFrey](https://github.com/PedroFrey)

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🤝 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Last Updated:** December 19, 2024  
**Repository:** [PedroFrey/WebDev](https://github.com/PedroFrey/WebDev)