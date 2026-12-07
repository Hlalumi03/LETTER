from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from app.database import engine, Base
from app.routers import category, clothing, user, cart, order, recommendation, review
from app.websocket import manager
from app.limiter import limiter
import os
from dotenv import load_dotenv
import logging

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")
    yield
    # Shutdown
    logger.info("Application shutting down")

app = FastAPI(
    title=os.getenv("APP_TITLE", "Clothing Shop API"),
    description=os.getenv("APP_DESCRIPTION", "A professional clothing shop API with clean architecture"),
    debug=os.getenv("DEBUG", "False").lower() == "true",
    lifespan=lifespan
)

@app.exception_handler(RequestValidationError)
async def log_validation_error(request: Request, exc: RequestValidationError):
    errors = [
        {
            "location": ".".join(str(part) for part in error.get("loc", ())),
            "message": error.get("msg", "Invalid input"),
        }
        for error in exc.errors()
    ]
    logger.warning(
        "Request validation failed for %s %s: %s",
        request.method,
        request.url.path,
        errors,
    )
    return await request_validation_exception_handler(request, exc)

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

# CORS middleware
origins_str = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000")
allow_origins = [origin.strip() for origin in origins_str.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(category.router, prefix="/api/v1", tags=["categories"])
app.include_router(clothing.router, prefix="/api/v1", tags=["clothing"])
app.include_router(user.router, prefix="/api/v1", tags=["users"])
app.include_router(cart.router, prefix="/api/v1", tags=["cart"])
app.include_router(order.router, prefix="/api/v1", tags=["orders"])
app.include_router(recommendation.router, prefix="/api/v1", tags=["recommendations"])
app.include_router(review.router, prefix="/api/v1", tags=["reviews"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Clothing Shop API"}

@app.get("/health")
def health_check():
    from datetime import datetime
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat() + "Z"}

@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"You said: {data}", websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000)

