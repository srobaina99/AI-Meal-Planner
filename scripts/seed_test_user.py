"""Seed a test user for development."""
import os
import sys
from uuid import UUID

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from sqlmodel import Session, create_engine, select

load_dotenv()

from app.models.user import User

# Hardcoded test user ID (same as in ChatState)
TEST_USER_ID = UUID("00000000-0000-0000-0000-000000000001")


def seed_test_user():
    """Create a test user if it doesn't exist."""
    db_url = os.getenv("DATABASE_URL")
    engine = create_engine(db_url)

    with Session(engine) as session:
        # Check if user already exists
        statement = select(User).where(User.id == TEST_USER_ID)
        existing_user = session.exec(statement).first()

        if existing_user:
            print(f"✓ Test user already exists: {existing_user.email}")
            return

        # Create test user
        test_user = User(
            id=TEST_USER_ID,
            email="test@lacena.dev",
            hashed_password="not_a_real_hash_dev_only",  # TODO: Use proper hashing when auth is implemented
        )

        session.add(test_user)
        session.commit()
        print(f"✓ Created test user: {test_user.email}")
        print(f"  ID: {test_user.id}")


if __name__ == "__main__":
    print("=== Seeding Test User ===")
    seed_test_user()
    print("\n✅ Test user ready!")

