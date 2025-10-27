import os
from dotenv import load_dotenv
import reflex as rx

# Import models so they're discovered by Alembic
import app.models  # noqa: F401

# Load environment variables from .env file
load_dotenv()

# Read DATABASE_URL from environment
database_url = os.getenv("DATABASE_URL")

config = rx.Config(
    app_name="app",
    plugins=[rx.plugins.TailwindV3Plugin()],
    disable_plugins=['reflex.plugins.sitemap.SitemapPlugin'],
    db_url=database_url
)