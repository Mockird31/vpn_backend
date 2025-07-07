import os
from dotenv import load_dotenv

load_dotenv()

class DBConfig:
    PostgresHost: str
    PostgresPort: str
    PostgresUser: str
    PostgresPassword: str
    PostgresDB: str
    MaxOpenConns: int
    MaxIdleConns: int
    MaxLifetime: int
    def parse(self):
        self.PostgresHost = os.getenv('POSTGRES_HOST', 'localhost')
        self.PostgresPort = os.getenv('POSTGRES_PORT', '5432')
        self.PostgresUser = os.getenv('POSTGRES_USER', 'postgres')
        self.PostgresPassword = os.getenv('POSTGRES_PASSWORD', 'password')
        self.PostgresDB = os.getenv('POSTGRES_DB', 'vpnapp')
        self.MaxOpenConns = int(os.getenv('MAX_OPEN_CONNS', "10"))
        self.MaxIdleConns = int(os.getenv('MAX_IDLE_CONNS', "5"))
        self.MaxLifetime = int(os.getenv('MAX_LIFETIME', "30"))

class Config:
    def __init__(self):
        self.db = DBConfig()
        self.db.parse()