from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate, UserUpdate, User, Token
from app.services.user_service import UserService
from app.auth import create_access_token, get_current_user
from app.limiter import limiter
from datetime import timedelta
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register", response_model=User)
@limiter.limit("5/minute")
def register(request: Request, user: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    try:
        new_user = service.create_user(user)
    except HTTPException as exc:
        logger.warning("Registration failed: %s", exc.detail)
        raise
    logger.info(f"User registered: {user.username}")
    return new_user

@router.post("/token", response_model=Token)
@limiter.limit("10/minute")
def login(request: Request, form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = UserService(db)
    db_user = service.authenticate_user(form_data.username, form_data.password)
    if not db_user:
        logger.warning(f"Failed login attempt for username: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": db_user.username}, expires_delta=access_token_expires
    )
    logger.info(f"User logged in: {db_user.username}")
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=User)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=User)
def update_user_me(user_update: UserUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = UserService(db)
    return service.update_user(current_user.id, user_update)

@router.get("/me/orders")
def read_user_orders(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    from app.services.order_service import OrderService
    service = OrderService(db)
    return service.get_orders_by_user(current_user.id)