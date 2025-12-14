from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.db import engine, Base
from fastapi.middleware.cors import CORSMiddleware
from app.models.user import User
from app.models.workout import Workout
from app.routers import auth
from app.routers import profile
from app.routers import workout

# Lifespan context manager (modern approach)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP: Code before yield runs when app starts
    try:
        with engine.connect() as connection:
            print("✅ Database connected successfully!")
        
        # Creates Tables :
        Base.metadata.create_all(bind=engine)
        
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        raise Exception("Cannot start application without database connection")
    
    yield  # App runs here (handles requests)
    
    # SHUTDOWN: Code after yield runs when app stops
    print("🔴 Application shutting down...")


# Initialize FastAPI with lifespan
app = FastAPI(
    title="Authentication System API",
    description="Learning authentication with FastAPI",
    version="1.0.0",
    lifespan=lifespan  # ← Pass the lifespan function here
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],  # ← Allow all methods (GET, POST, OPTIONS, etc.)
    allow_headers=["*"],  # ← Allow all headers
)

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(workout.router)

# Health check endpoint
@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            return {
                "status": "healthy",
                "database": "connected"
            }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Authentication System API",
        "status": "running",
        "docs": "/docs"
    }
