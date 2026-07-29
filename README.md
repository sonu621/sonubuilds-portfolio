# 🚀 SonuBuilds – Personal Portfolio

A modern, responsive, and fully dynamic developer portfolio built with **Python**, **Django**, **JavaScript**, **GSAP**, and **Tailwind CSS**.

This portfolio showcases my projects, skills, professional experience, and contact information through a premium UI powered by Django Admin, allowing all content to be managed dynamically without touching the code.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0+-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.0+-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![GSAP](https://img.shields.io/badge/GSAP-3.0+-88CE02?style=for-the-badge&logo=greensock&logoColor=white)](https://greensock.com/gsap/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

---

## 📸 Preview

> *Screenshots coming soon*

| Home | Projects | Experience | Contact |
|------|----------|------------|---------|
| Coming Soon | Coming Soon | Coming Soon | Coming Soon |

---

## ✨ Features

### 🎨 **Design & UI**
- 🎨 Modern premium UI with AWWW-inspired design
- 🌙 Dark theme with elegant gradients
- 📱 Fully responsive across all devices
- 🖱 Smooth scroll with Lenis
- ✨ Cinematic animations with GSAP

### 👨‍💻 **Content Management (Django Admin)**
- 👤 Dynamic Hero Section (Name, title, description)
- 🙋 Dynamic About Section (Bio, stats, image)
- 💼 Dynamic Projects (Title, description, images, tech stack)
- 🛠 Dynamic Skills (Categories, proficiency, icons)
- 📄 Resume Download with download tracking
- 💼 Work Experience Timeline
- 🔗 Dynamic Social Links
- 📧 Contact Form with database storage
- 🔍 SEO Management (Meta tags, OG tags)

### 🚀 **Performance & SEO**
- ⚡ Optimized loading with lazy loading
- 🔍 SEO optimized with dynamic meta tags
- 📊 Analytics ready
- 🖼 Media upload support

---

## 🛠 Tech Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.10+ | Programming Language |
| **Django** | 5.0+ | Web Framework |
| **SQLite** | - | Development Database |
| **PostgreSQL** | - | Production Database (Optional) |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| **HTML5** | - | Markup |
| **CSS3** | - | Styling |
| **Tailwind CSS** | 3.0+ | Utility-first CSS Framework |
| **JavaScript** | ES6+ | Interactivity |
| **GSAP** | 3.0+ | Animations |
| **Lenis** | 1.0+ | Smooth Scroll |

### Tools & Services
| Tool | Purpose |
|------|---------|
| **Git** | Version Control |
| **GitHub** | Repository Hosting |
| **VS Code** | IDE |
| **Django Admin** | Content Management |
| **Gmail SMTP** | Email Service |

---

## 📂 Project Structure
```
sonubuilds-portfolio/
│
├── config/ # Django project settings
│ ├── settings.py # Main settings
│ ├── urls.py # Main URLs
│ └── wsgi.py # WSGI configuration
│
├── portfolio/ # Main application
│ ├── models.py # Database models
│ ├── views.py # View logic
│ ├── admin.py # Admin panel configuration
│ ├── urls.py # Application URLs
│ ├── context_processors.py # Global context data
│ └── templates/
│ └── sections/ # Section templates
│ ├── hero.html
│ ├── about.html
│ ├── experience.html
│ ├── projects.html
│ ├── skills.html
│ ├── resume.html
│ ├── contact.html
│ └── footer.html
│
├── templates/ # Base templates
│ ├── base.html # Base template
│ └── home.html # Homepage
│
├── static/ # Static files (CSS, JS, Images)
│ ├── css/
│ ├── js/
│ └── images/
│
├── media/ # User-uploaded files
│ ├── about/
│ ├── projects/
│ ├── resumes/
│ └── companies/
│
├── theme/ # Tailwind CSS theme
│ ├── static_src/
│ └── static/
│
├── .env # Environment variables (not in git)
├── .env.example # Example environment variables
├── .gitignore # Git ignore file
├── manage.py # Django management script
├── requirements.txt # Python dependencies
├── Procfile.tailwind # Tailwind build process
└── README.md # Project documentation
```

---

## 🗄 Database Models

The project includes the following dynamic models, all manageable through Django Admin:

| Model | Description | Fields |
|-------|-------------|--------|
| **Hero** | Hero section content | Name, title, description, image |
| **About** | About section | Bio, stats, image |
| **Skill** | Skills with categories | Name, icon, percentage, category |
| **Project** | Project showcase | Title, description, images, tech stack, status |
| **ProjectImage** | Multiple project images | Image, alt text, order |
| **Experience** | Work experience | Company, position, dates, responsibilities, tech stack |
| **Resume** | Resume/CV | File, version, download count |
| **SocialLink** | Social media links | Platform, URL, icon |
| **ContactInfo** | Contact details | Email, phone, location, availability |
| **ContactMessage** | Contact form submissions | Name, email, subject, message |
| **SEO** | SEO settings | Meta tags, OG tags, favicon |

---

## ⚙ Installation

### Prerequisites
- Python 3.10+
- Git
- Virtual Environment (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/sonubuilds-portfolio.git
```
- cd sonubuilds-portfolio

## Step 2: Create Virtual Environment
# Windows
- python -m venv venv
- venv\Scripts\activate

# macOS/Linux
- python3 -m venv venv
- source venv/bin/activate

## Step 3: Install Dependencies
- pip install -r requirements.txt

## Step 4: Set Up Environment Variables
# Copy example env file
- cp .env.example .env

# Edit .env with your values
- nano .env

# Required environment variables:
- SECRET_KEY=your-secret-key
- DEBUG=True
- EMAIL_HOST_USER=your-email@gmail.com
- EMAIL_HOST_PASSWORD=your-app-password

## Step 5: Run Migrations
- python manage.py makemigrations
- python manage.py migrate

## Step 6: Create Superuser
- python manage.py createsuperuser

## Step 7: Install Tailwind CSS
- cd theme
- npm install
- npm run build
- cd ..

## Step 8: Load Dummy Data (Optional)
- python manage.py load_experience_data
- python manage.py load_projects_data
- python manage.py load_skills_data
- python manage.py load_social_links

## Step 9: Run Server
- python manage.py runserver

## Step 10: Access the Website
- http://127.0.0.1:8000/

# ⭐ Support
If you found this project useful, please consider giving it a ⭐ on GitHub!

It helps and motivates me to build more open-source projects.

# 🤝 Contributing
Contributions, suggestions, and feedback are always welcome!

# 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

