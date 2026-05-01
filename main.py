from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager
from config.connection import Base, engine, get_db

# import user model and sender model to ensure tables are created
from modules.users.models.user_models import User
from modules.sender_profile.models.sender_model import Sender

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown (add cleanup here if needed)

app = FastAPI(
    title="Invoice Autotracker",
    description="Automated invoice tracking and reminder system",
    version="1.0.0",
    lifespan=lifespan
)




from sqlalchemy import text
from datetime import datetime
import time

@app.get("/health", tags=["Health"])
def health(db=Depends(get_db)):
    start = time.time()
    db_status = "ok"
    error = None
    try:
        db.execute(text("SELECT 1"))
    except Exception as e:
        db_status = "error"
        error = str(e)
    status = "ok" if db_status == "ok" else "degraded"
    return {
        "status": status,
        "timestamp": datetime.utcnow().isoformat(),
        "response_time_ms": round((time.time() - start) * 1000, 2),
        "services": {
            "database": db_status
        },
        "error": error  # will be None if OK
    }





from modules.users.routers.user_routers import user_router as users_router
from modules.auth.routers.auth_routes import auth_router as auth_router
from modules.sender_profile.routers.sender_routers import sender_router as sender_router

# Routers — uncomment as you build each module
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(users_router, prefix="/users", tags=["Users"])
app.include_router(sender_router, prefix="/senders", tags=["Senders"])