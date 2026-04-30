#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
# PythonAnywhere Setup Script — Thoughts Corner
# Run this ONCE in a PythonAnywhere Bash console after cloning the repo.
#
# Usage:
#   bash pa_setup.sh YOUR_PA_USERNAME
#
# Example:
#   bash pa_setup.sh john
# ─────────────────────────────────────────────────────────────────────────────

set -e  # stop on any error

PA_USER="${1:?Usage: bash pa_setup.sh YOUR_PYTHONANYWHERE_USERNAME}"
PROJECT_DIR="/home/$PA_USER/thoughts-corner"
VENV_DIR="$PROJECT_DIR/venv"

echo ""
echo "======================================================"
echo "  Thoughts Corner — PythonAnywhere Setup"
echo "  User     : $PA_USER"
echo "  Directory: $PROJECT_DIR"
echo "======================================================"
echo ""

# ── 1. Virtual environment ────────────────────────────────────────────────────
echo "[1/5] Creating virtual environment with Python 3.10..."
python3.10 -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"

# ── 2. Install packages ───────────────────────────────────────────────────────
echo "[2/5] Installing packages from requirements.txt..."
pip install --upgrade pip --quiet
pip install -r "$PROJECT_DIR/requirements.txt"

# ── 3. Create .env file ───────────────────────────────────────────────────────
echo "[3/5] Creating .env file..."

# Generate a secure secret key
SECRET=$(python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")

cat > "$PROJECT_DIR/.env" <<EOF
SECRET_KEY=$SECRET
DEBUG=False
ALLOWED_HOSTS=$PA_USER.pythonanywhere.com
EOF

echo "      .env written with a fresh SECRET_KEY"
echo "      ALLOWED_HOSTS set to: $PA_USER.pythonanywhere.com"

# ── 4. Migrate & collect static files ────────────────────────────────────────
echo "[4/5] Running migrations..."
cd "$PROJECT_DIR"
python manage.py migrate --noinput

echo "      Collecting static files..."
python manage.py collectstatic --noinput

# ── 5. Done ───────────────────────────────────────────────────────────────────
echo ""
echo "[5/5] Setup complete!"
echo ""
echo "------------------------------------------------------"
echo "  NEXT STEPS (do these in the PythonAnywhere Web tab)"
echo "------------------------------------------------------"
echo ""
echo "  1. Source code dir  : $PROJECT_DIR"
echo "  2. Virtualenv path  : $VENV_DIR"
echo "  3. WSGI config file : paste contents of pa_wsgi.py"
echo "     (replace YOUR_USERNAME with: $PA_USER)"
echo ""
echo "  4. Static files:"
echo "     URL       : /static/"
echo "     Directory : $PROJECT_DIR/staticfiles"
echo ""
echo "  5. Click the green Reload button"
echo ""
echo "  6. Create your admin user:"
echo "     python manage.py createsuperuser"
echo ""
echo "  Visit: https://$PA_USER.pythonanywhere.com"
echo "------------------------------------------------------"
