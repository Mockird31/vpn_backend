import uvicorn
from fastapi import FastAPI
from subscription.router import router as subscription_router  # Более явный импорт
from contextlib import asynccontextmanager
from config.config import Config
from db.database import DBConnection

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Welcome to the VPN App!")
    cfg = Config()
    await DBConnection().initialized(cfg)
    await DBConnection().create_tables()
    yield
    await DBConnection().close()

app = FastAPI(lifespan=lifespan)
app.include_router(subscription_router)

if __name__ == "__main__":
    print("Database initialized successfully.")
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)