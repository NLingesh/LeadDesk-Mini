from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import hash_password
from app.models.admin import Admin


def ensure_default_admin(db: Session) -> None:
    settings = get_settings()
    email = settings.admin_email.lower()
    if not db.query(Admin).filter(Admin.email == email).first():
        db.add(Admin(email=email, password_hash=hash_password(settings.admin_password)))
        db.commit()
