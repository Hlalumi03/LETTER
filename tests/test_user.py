import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.auth import create_access_token, get_current_user, get_db
from app.database import Base
from app.services.user_service import UserService
from app.schemas.user import UserCreate, UserUpdate
from fastapi import HTTPException

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_user(db_session):
    service = UserService(db_session)
    user_data = UserCreate(first_name="Test", last_name="User", username="testuser", email="test@example.com", password="password123")
    user = service.create_user(user_data)
    assert user.first_name == "Test"
    assert user.last_name == "User"
    assert user.username == "testuser"
    assert user.email == "test@example.com"

def test_authenticate_user(db_session):
    service = UserService(db_session)
    user_data = UserCreate(first_name="Test", last_name="User", username="testuser", email="test@example.com", password="password123")
    service.create_user(user_data)
    user = service.authenticate_user("testuser", "password123")
    assert user is not None
    assert user.username == "testuser"

def test_authenticate_wrong_password(db_session):
    service = UserService(db_session)
    user_data = UserCreate(first_name="Test", last_name="User", username="testuser", email="test@example.com", password="password123")
    service.create_user(user_data)
    user = service.authenticate_user("testuser", "wrongpassword")
    assert user is False

def test_current_user_endpoint_uses_database_session(db_session):
    service = UserService(db_session)
    service.create_user(
        UserCreate(
            first_name="Test",
            last_name="User",
            username="testuser",
            email="test@example.com",
            password="password123",
        )
    )
    app = FastAPI()

    @app.get("/me")
    def read_me(user=Depends(get_current_user)):
        return {"username": user.username}

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    token = create_access_token({"sub": "testuser"})
    response = TestClient(app).get(
        "/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json() == {"username": "testuser"}

def test_update_user_keeps_names_and_updates_profile(db_session):
    service = UserService(db_session)
    user_data = UserCreate(first_name="Test", last_name="User", username="testuser", email="test@example.com", password="password123")
    user = service.create_user(user_data)

    updated_user = service.update_user(
        user.id,
        UserUpdate(username="updateduser", email="updated@example.com"),
    )

    assert updated_user.first_name == "Test"
    assert updated_user.last_name == "User"
    assert updated_user.username == "updateduser"
    assert updated_user.email == "updated@example.com"

def test_create_user_rejects_duplicate_email(db_session):
    service = UserService(db_session)
    service.create_user(
        UserCreate(
            first_name="Test",
            last_name="User",
            username="testuser",
            email="Test@example.com",
            password="password123",
        )
    )

    with pytest.raises(HTTPException) as exc_info:
        service.create_user(
            UserCreate(
                first_name="Another",
                last_name="User",
                username="anotheruser",
                email="test@example.com",
                password="password123",
            )
        )

    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Email already registered"

def test_update_user_rejects_duplicate_username_and_email(db_session):
    service = UserService(db_session)
    first = service.create_user(
        UserCreate(
            first_name="First",
            last_name="User",
            username="first",
            email="first@example.com",
            password="password123",
        )
    )
    service.create_user(
        UserCreate(
            first_name="Second",
            last_name="User",
            username="second",
            email="second@example.com",
            password="password123",
        )
    )

    with pytest.raises(HTTPException) as username_error:
        service.update_user(first.id, UserUpdate(username="second"))
    assert username_error.value.detail == "Username already registered"

    with pytest.raises(HTTPException) as email_error:
        service.update_user(first.id, UserUpdate(email="SECOND@example.com"))
    assert email_error.value.detail == "Email already registered"