<div align="center">

# 💭 Thoughts Corner

**A full-stack blog platform where ideas find their home.**

[![Django](https://img.shields.io/badge/Django-5.2.13-0C4B33?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-CDN-38BDF8?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[![Live Demo](https://img.shields.io/badge/🌐_Live_Demo-farhan087.pythonanywhere.com-6366f1?style=for-the-badge)](https://farhan087.pythonanywhere.com)

</div>

---

## 📖 About

**Thoughts Corner** is a clean, modern blogging platform built with Django and styled with Tailwind CSS. Users can sign up, write posts, like and comment on each other's content, and view public profiles — all in a responsive, mobile-friendly interface.

> Built as a full-stack learning project covering authentication, CRUD, relational models, and cloud deployment.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 **Authentication** | Sign up, log in, log out — session-based with Django's built-in auth |
| ✏️ **Write Posts** | Create, edit, and delete your own blog posts |
| 📖 **Read All Posts** | Homepage shows all posts sorted by newest first |
| ❤️ **Like System** | Like or unlike any post — one like per user enforced at DB level |
| 💬 **Comments** | Add comments on any post; threaded display oldest-first |
| 👤 **User Profiles** | Public profile with post count, total likes, total comments |
| 📱 **Responsive Design** | Mobile-first layout using Tailwind CSS |
| 🛡️ **Permission Guards** | Only post authors can edit or delete their own content |
| ⚡ **Flash Messages** | Success/error feedback on all actions |
| 🔧 **Django Admin** | Full admin panel for Posts, Comments, and Likes |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Django 5.2.13 |
| **Language** | Python 3.10 |
| **Frontend** | Tailwind CSS (Play CDN) |
| **Database** | SQLite (dev) / PostgreSQL (prod-ready) |
| **Auth** | Django built-in `django.contrib.auth` |
| **Static Files** | WhiteNoise |
| **WSGI Server** | Gunicorn |
| **Hosting** | PythonAnywhere |
| **Config** | python-decouple + `.env` |

---

## 📸 Pages

```
/                           → Homepage — all posts grid
/post/create/               → Write a new post
/post/<id>/                 → Full post with likes & comments
/post/<id>/edit/            → Edit post (author only)
/post/<id>/delete/          → Delete post (author only)
/post/<id>/like/            → Like / unlike toggle
/profile/<username>/        → Public user profile
/signup/                    → Create account
/accounts/login/            → Log in
/accounts/logout/           → Log out
/admin/                     → Django admin panel
```

---

## 🗄️ Data Models

```
User  (Django built-in)
 │
 ├──< Post
 │     title       CharField(200)
 │     content     TextField
 │     author      FK → User
 │     created_at  DateTimeField (auto)
 │     updated_at  DateTimeField (auto)
 │
 ├──< Comment
 │     post        FK → Post
 │     author      FK → User
 │     content     TextField
 │     created_at  DateTimeField (auto)
 │
 └──< Like
       user        FK → User
       post        FK → Post
       [unique_together: (user, post)]
```

---

## 🚀 Local Development Setup

### Prerequisites
- Python 3.10+
- Git

### 1. Clone the repository
```bash
git clone https://github.com/DwighttSchrutee/ThoughtsCorner.git
cd ThoughtsCorner
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file
```bash
cp .env.example .env
```

Edit `.env` with your values:
```env
SECRET_KEY=your-long-random-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

Generate a secure secret key:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create an admin user (optional)
```bash
python manage.py createsuperuser
```

### 7. Start the development server
```bash
python manage.py runserver
```

Visit **`http://127.0.0.1:8000`** — you're live locally!

---

## 🌍 Deploy to PythonAnywhere (Free)

### 1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com) — free, no card needed.

### 2. Open a Bash console and clone the repo
```bash
git clone https://github.com/DwighttSchrutee/ThoughtsCorner.git
cd ThoughtsCorner
```

### 3. Run the setup script
```bash
bash pa_setup.sh YOUR_PYTHONANYWHERE_USERNAME
```

This script automatically:
- Creates a Python 3.10 virtual environment
- Installs all packages
- Generates a secure `SECRET_KEY`
- Writes your `.env`
- Runs migrations
- Collects static files

### 4. Configure the Web tab

| Field | Value |
|---|---|
| Source code | `/home/<username>/ThoughtsCorner` |
| Virtualenv | `/home/<username>/ThoughtsCorner/venv` |
| Static URL | `/static/` |
| Static Directory | `/home/<username>/ThoughtsCorner/staticfiles` |

### 5. Paste the WSGI config

Click the WSGI configuration file link → delete all → paste from `pa_wsgi.py` (update `YOUR_USERNAME`).

### 6. Reload & visit your site 🎉

```
https://YOUR_USERNAME.pythonanywhere.com
```

> 💡 PythonAnywhere free sites stay live as long as you log in once a month.

---

## 📁 Project Structure

```
ThoughtsCorner/
│
├── blog/                        # Main application
│   ├── migrations/              # Database migrations
│   ├── templates/blog/          # HTML templates
│   │   ├── home.html            # Post listing + hero
│   │   ├── post_detail.html     # Full post + comments + likes
│   │   ├── post_form.html       # Create / edit post
│   │   ├── post_confirm_delete.html
│   │   └── profile.html         # User profile page
│   ├── admin.py                 # Admin registrations
│   ├── forms.py                 # PostForm, CommentForm, SignUpForm
│   ├── models.py                # Post, Comment, Like
│   ├── urls.py                  # All blog URL patterns
│   └── views.py                 # All view functions
│
├── core/                        # Django project config
│   ├── settings.py              # Production-ready settings
│   ├── urls.py                  # Root URL configuration
│   ├── wsgi.py                  # WSGI entry point
│   └── asgi.py
│
├── templates/                   # Global templates
│   ├── base.html                # Base layout (navbar, footer, messages)
│   └── registration/
│       ├── login.html
│       └── signup.html
│
├── .env.example                 # Environment variable template
├── .gitignore                   # Git exclusions
├── manage.py                    # Django management
├── pa_setup.sh                  # PythonAnywhere one-shot setup script
├── pa_wsgi.py                   # PythonAnywhere WSGI config template
├── requirements.txt             # Python dependencies
└── README.md
```

---

## ⚙️ Environment Variables

| Variable | Required | Description |
|---|---|---|
| `SECRET_KEY` | ✅ Yes | Django secret key — generate with `get_random_secret_key()` |
| `DEBUG` | ✅ Yes | `True` for dev, `False` for production |
| `ALLOWED_HOSTS` | ✅ Yes | Comma-separated list of allowed hostnames |
| `DATABASE_URL` | ❌ Optional | Defaults to SQLite. Set to `postgres://...` for PostgreSQL |

---

## 🤝 Contributing

Contributions are welcome!

```bash
# Fork the repo, then:
git checkout -b feature/your-feature-name
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
# Open a Pull Request
```

---

## 📄 License

This project is licensed under the **MIT License** — free to use, modify, and distribute.

---

<div align="center">

Made with ❤️ using Django & Tailwind CSS

⭐ Star this repo if you found it useful!

</div>
