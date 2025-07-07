import uvicorn
from fastapi import FastAPI
from subscription import router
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
app.include_router(router.router)

if __name__ == "__main__":
    print("Database initialized successfully.")
    uvicorn.run("vpnapp.main", host="0.0.0.0", port=8080, reload=True)