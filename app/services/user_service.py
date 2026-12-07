from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func
from fastapi import HTTPException
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
import bcrypt

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, user: UserCreate) -> User:
        # Validate password length (bcrypt limit is 72 bytes)
        password_bytes = user.password.encode('utf-8')
        if len(password_bytes) > 72:
            raise HTTPException(status_code=400, detail="Password too long (max 72 bytes)")

        if self.get_user_by_username(user.username):
            raise HTTPException(status_code=400, detail="Username already registered")
        if self.get_user_by_email(user.email):
            raise HTTPException(status_code=400, detail="Email already registered")

        hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode('utf-8')
        db_user = User(
            first_name=user.first_name,
            last_name=user.last_name,
            username=user.username,
            email=user.email,
            hashed_password=hashed_password,
        )
        self.db.add(db_user)
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Username or email already registered") from exc
        self.db.refresh(db_user)
        return db_user

    def get_user_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def get_user_by_email(self, email: str):
        normalized_email = email.strip().lower()
        return self.db.query(User).filter(func.lower(User.email) == normalized_email).first()

    def authenticate_user(self, username: str, password: str):
        user = self.get_user_by_username(username)
        if not user:
            return False

        # Validate password length for authentication
        password_bytes = password.encode('utf-8')
        if len(password_bytes) > 72:
            return False  # Password too long, cannot match stored hash

        if not bcrypt.checkpw(password_bytes, user.hashed_password.encode('utf-8')):
            return False
        return user

    def update_user(self, user_id: int, user_update: UserUpdate) -> User:
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        if user_update.username is not None:
            existing = self.db.query(User).filter(
                User.username == user_update.username.strip(),
                User.id != user_id,
            ).first()
            if existing:
                raise HTTPException(status_code=400, detail="Username already registered")
            user.username = user_update.username.strip()
        if user_update.email is not None:
            normalized_email = user_update.email.strip().lower()
            existing = self.db.query(User).filter(
                func.lower(User.email) == normalized_email,
                User.id != user_id,
            ).first()
            if existing:
                raise HTTPException(status_code=400, detail="Email already registered")
            user.email = normalized_email
        if user_update.password:
            password_bytes = user_update.password.encode('utf-8')
            if len(password_bytes) > 72:
                raise HTTPException(status_code=400, detail="Password too long (max 72 bytes)")
            user.hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode('utf-8')
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Username or email already registered") from exc
        self.db.refresh(user)
        return user