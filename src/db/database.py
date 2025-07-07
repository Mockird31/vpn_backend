from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config.config import Config
from patterns.patterns import SingletonMeta
from db.models import Base

class DBConnection(metaclass=SingletonMeta):
    def __init__(self):
        self.engine = None
        self.new_session = None
        self._initialized = False 

    async def initialized(self, config: Config):
        if self._initialized:
            return 
        
        self.config = config
        self.dsn = f"postgresql+asyncpg://{self.config.db.PostgresUser}:{self.config.db.PostgresPassword}@" \
                  f"{self.config.db.PostgresHost}:{self.config.db.PostgresPort}/{self.config.db.PostgresDB}"
    
        self.engine = create_async_engine(
            self.dsn,
            pool_size=self.config.db.MaxOpenConns,
            max_overflow=self.config.db.MaxIdleConns,
            pool_timeout=self.config.db.MaxLifetime,
            pool_pre_ping=True,
            echo=False
        )
        self.new_session = async_sessionmaker(self.engine, expire_on_commit=False)
        self._initialized = True

    def get_session(self):
        if not self._initialized:
            raise RuntimeError("Database connection not initialized. Call initialize() first.")
        return self.new_session()

    async def create_tables(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def delete_tables(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)

    async def close(self):
        if self.engine:
            await self.engine.dispose()
