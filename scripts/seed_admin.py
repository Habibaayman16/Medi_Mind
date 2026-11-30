from sqlalchemy import select

from app.core.config import settings
from app.db.session import SessionLocal
from app.models import User
from app.core.security import hash_password


def main() -> None:
    if not settings.ADMIN_EMAIL or not settings.ADMIN_PASSWORD:
        print("ERROR: ADMIN_EMAIL and ADMIN_PASSWORD must be set in .env")
        return

    db = SessionLocal()
    try:
        existing_admin = db.scalar(select(User).where(User.role == "admin"))
        if existing_admin:
            print(f"Admin already exists ({existing_admin.email}). Nothing to do.")
            return

        email = settings.ADMIN_EMAIL.lower()
        if db.scalar(select(User).where(User.email == email)):
            print("ERROR: a user with this email already exists but is not an admin.")
            return

        admin = User(
            email=email,
            full_name="System Admin",
            password_hash=hash_password(settings.ADMIN_PASSWORD),
            role="admin",
            status="active",
        )
        db.add(admin)
        db.commit()
        print(f"Admin created: {email}")
    finally:
        db.close()


if __name__ == "__main__":
    main()