import os
from dotenv import load_dotenv

load_dotenv()

SERVER_USERNAME = os.getenv("SERVER_USERNAME")
SERVER_PASSWORD = os.getenv("SERVER_PASSWORD")
SERVER_URL = os.getenv("SERVER_URL")
