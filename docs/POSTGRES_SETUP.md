# 🐘 PostgreSQL Setup Guide

## Quick Start

If you already have PostgreSQL running locally and just need to connect it:

1. **Get your connection string:**
   ```bash
   # Default local PostgreSQL
   postgresql://user:password@localhost:5432/lacena_dev
   ```

2. **Add to `.env`:**
   ```bash
   DATABASE_URL=postgresql://user:password@localhost:5432/lacena_dev
   ```

3. **Update `rxconfig.py`:**
   ```python
   config = rx.Config(
       app_name="app",
       plugins=[rx.plugins.TailwindV3Plugin()],
       db_url="postgresql://user:password@localhost:5432/lacena_dev"
   )
   ```

4. **Test connection:**
   ```bash
   reflex db init
   reflex db migrate
   reflex run
   ```

---

## Installation

### macOS (with Homebrew)

**1. Install PostgreSQL**
```bash
brew install postgresql@15
```

**2. Start PostgreSQL service**
```bash
# Start PostgreSQL now
brew services start postgresql@15

# (Optional) Stop later
brew services stop postgresql@15

# Check status
brew services list
```

**3. Create a database user and database**
```bash
# Connect to PostgreSQL
psql postgres

# Inside psql prompt:
CREATE USER lacena_dev WITH PASSWORD 'your_secure_password';
ALTER ROLE lacena_dev CREATEDB;
CREATE DATABASE lacena_dev OWNER lacena_dev;

# Verify
\du
\l

# Exit
\q
```

**4. Test connection**
```bash
psql -U lacena_dev -d lacena_dev -h localhost
```

---

### Ubuntu/Debian

**1. Install PostgreSQL**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**2. Start PostgreSQL service**
```bash
sudo systemctl start postgresql
sudo systemctl enable postgresql  # Auto-start on boot
```

**3. Create user and database**
```bash
# Switch to postgres user
sudo -u postgres psql

# Inside psql:
CREATE USER lacena_dev WITH PASSWORD 'your_secure_password';
ALTER ROLE lacena_dev CREATEDB;
CREATE DATABASE lacena_dev OWNER lacena_dev;
\q
```

**4. Allow password authentication** (if needed)
```bash
# Edit PostgreSQL config
sudo nano /etc/postgresql/15/main/pg_hba.conf

# Change line:
# local   all             postgres                                peer
# to:
local   all             postgres                                md5

# Restart PostgreSQL
sudo systemctl restart postgresql
```

---

### Windows

**1. Download PostgreSQL installer**
- Visit: https://www.postgresql.org/download/windows/
- Download PostgreSQL 15 (or latest stable)

**2. Run installer**
- Follow GUI setup
- Remember password for `postgres` superuser
- Accept default port: 5432

**3. Verify installation**
```cmd
# Open Command Prompt
psql -U postgres
```

**4. Create user and database**
```sql
CREATE USER lacena_dev WITH PASSWORD 'your_secure_password';
ALTER ROLE lacena_dev CREATEDB;
CREATE DATABASE lacena_dev OWNER lacena_dev;
```

---

## Environment Configuration

### 1. Create `.env` file

```bash
# From project root
cp .env.example .env
```

### 2. Edit `.env`

```bash
# Google Gemini API
GOOGLE_API_KEY=your_actual_api_key_here

# PostgreSQL Connection
DATABASE_URL=postgresql://lacena_dev:your_secure_password@localhost:5432/lacena_dev
```

**Connection String Format**:
```
postgresql://[user]:[password]@[host]:[port]/[database]
```

| Part | Example | Notes |
|------|---------|-------|
| `user` | `lacena_dev` | PostgreSQL username |
| `password` | `secure_pass` | Password (URL-encode if special chars: `%40` for `@`) |
| `host` | `localhost` | Database server address |
| `port` | `5432` | Default PostgreSQL port |
| `database` | `lacena_dev` | Database name |

---

## Reflex Configuration

### Update `rxconfig.py`

```python
import reflex as rx

config = rx.Config(
    app_name="app",
    plugins=[rx.plugins.TailwindV3Plugin()],
    
    # PostgreSQL database configuration
    db_url="postgresql://lacena_dev:your_secure_password@localhost:5432/lacena_dev",
    
    # (Optional) Database settings
    sqlalchemy_logging=False,  # Disable SQL query logging (verbose)
    sqlalchemy_echo=False,     # Disable SQL statement echo
)
```

### Important: Don't Commit Secrets

Make sure `.env` is in `.gitignore`:

```bash
# .gitignore
.env
.env.local
.env.*.local
```

---

## Database Initialization

### 1. Initialize Database Tables

```bash
# Create all tables based on SQLModel definitions
reflex db init
```

This runs Alembic migrations and creates all tables defined in your models.

### 2. Verify Tables Created

```bash
# Connect to database
psql -U lacena_dev -d lacena_dev

# List all tables
\dt

# Quit
\q
```

You should see:
- `user` - User accounts
- `household_member` - Family profiles
- `ingredient` - Normalized ingredients
- `meal_plan` - Meal plan containers
- `meal` - Individual meals
- `meal_ingredient` - Junction table
- `shopping_list` - Shopping lists
- `shopping_list_item` - Shopping list items
- `chat_message` - Chat history

---

## Testing Connection

### Option 1: Test Reflex Connection

```bash
# Activate venv
source venv/bin/activate

# Initialize database
reflex db init

# Run development server
reflex run
```

If no errors, your connection is working!

### Option 2: Manual PostgreSQL Test

```bash
# Connect to database
psql -U lacena_dev -d lacena_dev -h localhost

# Inside psql, run a test query
SELECT version();

# Should show PostgreSQL version info
# If successful, connection is working
```

### Option 3: Test with Python

```bash
python3 << 'EOF'
import os
from sqlalchemy import create_engine

db_url = os.getenv("DATABASE_URL")
if not db_url:
    print("ERROR: DATABASE_URL not set in .env")
    exit(1)

try:
    engine = create_engine(db_url)
    with engine.connect() as conn:
        result = conn.execute("SELECT version()")
        print("✅ Database connection successful!")
        print(result.fetchone())
except Exception as e:
    print(f"❌ Connection failed: {e}")
EOF
```

---

## Troubleshooting

### "Connection refused" Error

**Cause**: PostgreSQL is not running

**Solution**:
```bash
# macOS
brew services start postgresql@15

# Ubuntu/Debian
sudo systemctl start postgresql

# Windows - Check Services app or use:
# psql -U postgres (to test)
```

---

### "FATAL: role does not exist" Error

**Cause**: User `lacena_dev` not created

**Solution**:
```bash
psql -U postgres

# Inside psql:
CREATE USER lacena_dev WITH PASSWORD 'your_password';
ALTER ROLE lacena_dev CREATEDB;
```

---

### "ERROR: database does not exist" Error

**Cause**: Database `lacena_dev` not created

**Solution**:
```bash
psql -U postgres

# Inside psql:
CREATE DATABASE lacena_dev OWNER lacena_dev;
\q
```

---

### "Authentication failed for user" Error

**Cause**: Wrong password in `.env`

**Solution**:
```bash
# Verify correct connection string
# postgresql://user:password@host:port/database

# Test directly:
psql -U lacena_dev -d lacena_dev -h localhost
# (Enter password when prompted)

# If works, update .env
```

---

### "Port 5432 already in use" Error

**Cause**: Multiple PostgreSQL instances or port conflict

**Solution**:
```bash
# Find process using port 5432
lsof -i :5432  # macOS/Linux

# Kill the process
kill -9 <PID>

# Or specify different port in connection string:
# postgresql://user:password@localhost:5433/lacena_dev
```

---

### SQLAlchemy ImportError

**Cause**: `psycopg` driver not installed

**Solution**:
```bash
pip install psycopg[binary]>=3.1.8
pip freeze > requirements.txt
```

---

## Connection String Variations

### Local with Default Settings
```
postgresql://postgres:password@localhost/lacena_dev
```

### With Custom Port
```
postgresql://lacena_dev:password@localhost:5433/lacena_dev
```

### Remote Database (Example)
```
postgresql://lacena_dev:password@db.example.com:5432/lacena_dev
```

### Using Socket (Unix only)
```
postgresql://lacena_dev:password@/lacena_dev?host=/var/run/postgresql
```

### With Special Characters (URL-encoded)
```
# Original: p@ss%word
# Encoded: p%40ss%25word
postgresql://lacena_dev:p%40ss%25word@localhost/lacena_dev
```

---

## Common PostgreSQL Commands

### Connection

```bash
# Connect as specific user
psql -U lacena_dev -d lacena_dev -h localhost

# Connect with password prompt
psql -U lacena_dev -d lacena_dev -h localhost -W

# Connect to default database
psql -U lacena_dev
```

### Inside psql

```bash
# List databases
\l

# List tables
\dt

# List users/roles
\du

# Describe table structure
\d table_name

# View table data
SELECT * FROM table_name;

# Quit psql
\q
```

### Database Management

```bash
# Backup database
pg_dump -U lacena_dev lacena_dev > backup.sql

# Restore database
psql -U lacena_dev lacena_dev < backup.sql

# Delete database
dropdb -U postgres lacena_dev
```

---

## Development Workflow

### First Time Setup

```bash
# 1. Install PostgreSQL (see above)
# 2. Create user and database (see above)
# 3. Clone repo
git clone <your-repo>
cd AI-Meal-Planner

# 4. Create virtual environment
python -m venv venv
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Configure .env
cp .env.example .env
# Edit .env with your credentials

# 7. Initialize database
reflex db init

# 8. Run development server
reflex run
```

### Daily Development

```bash
# Activate venv
source venv/bin/activate

# Run server
reflex run

# In another terminal, run migrations if you changed models
reflex db migrate
```

### After Changing Models

```bash
# If you add/modify SQLModel classes, create a migration
reflex db migrate --auto -m "describe your change"

# Apply migrations
reflex db migrate

# Restart server
# (Ctrl+C then `reflex run` again)
```

---

## Next Steps

1. ✅ Install PostgreSQL
2. ✅ Create user and database
3. ✅ Add DATABASE_URL to `.env`
4. ✅ Update `rxconfig.py`
5. ✅ Run `reflex db init`
6. → Now ready to implement SQLModel schemas and services!

See `DATABASE_MIGRATION.md` for the next steps on creating models and migrations.
