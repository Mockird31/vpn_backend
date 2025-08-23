import aiohttp
import json
import subprocess
import asyncio
from pathlib import Path
from typing import Dict, Optional
from server_config import SERVER_PASSWORD, SERVER_USERNAME, SERVER_URL

COOKIES_PATH = Path("/app/data/cookies.txt")  # Изменили на .txt


def ensure_data_dir():
    """Создает папку для данных если её нет"""
    COOKIES_PATH.parent.mkdir(parents=True, exist_ok=True)

def parse_netscape_cookies(cookies_content: str) -> Dict[str, str]:
    """Парсит куки в формате Netscape (curl -c)"""
    cookies = {}
    for line in cookies_content.strip().split('\n'):
        if line.startswith('#') or not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) >= 7:
            name = parts[5]
            value = parts[6]
            cookies[name] = value
    return cookies

def load_cookies_from_file() -> Dict[str, str]:
    """Загружает куки из файла в формате Netscape"""
    if COOKIES_PATH.exists():
        try:
            with open(COOKIES_PATH, 'r') as f:
                content = f.read()
            return parse_netscape_cookies(content)
        except Exception:
            return {}
    return {}

def parse_data(cookies_content: str) -> Dict[str, str]:
    """Парсит данные из строки"""
    data = {}
    for line in cookies_content.strip().split('\n'):
        if line.startswith('#') or not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) >= 7:
            name = parts[5]
            value = parts[6]
            data[name] = value
    return data

async def login_with_curl() -> bool:
    """Логин через curl команду с сохранением куки"""
    ensure_data_dir()
    
    # curl команда для логина с сохранением куки
    cmd = [
        'curl',
        '-c', str(COOKIES_PATH),  # сохранить куки в файл
        '-X', 'POST',
        '-H', 'Content-Type: application/json',
        '-d', json.dumps({"username": SERVER_USERNAME, "password": SERVER_PASSWORD}),
        f"{SERVER_URL}/login"
    ]
    
    try:
        result = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await result.communicate()
        
        return result.returncode == 0 and COOKIES_PATH.exists()
    except Exception:
        return False

async def create_session() -> aiohttp.ClientSession:
    """Создает сессию с загруженными куки"""
    cookie_jar = aiohttp.CookieJar()
    
    # Загружаем куки из файла
    saved_cookies = load_cookies_from_file()
    for name, value in saved_cookies.items():
        cookie_jar.update_cookies({name: value})
    
    return aiohttp.ClientSession(
        cookie_jar=cookie_jar,
        timeout=aiohttp.ClientTimeout(total=30)
    )

async def api_request_with_curl(base_url: str, endpoint: str, method: str = "GET", data: Optional[dict] = None):
    """Выполняет запрос через curl с куки"""
    ensure_data_dir()
    
    cmd = [
        'curl',
        '-b', str(COOKIES_PATH),  # использовать куки из файла
        '-X', method.upper(),
        '-H', 'Content-Type: application/json'
    ]
    
    if data:
        cmd.extend(['-d', json.dumps(data)])
    
    cmd.append(f"{base_url}{endpoint}")
    
    try:
        result = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await result.communicate()
        
        if result.returncode == 0:
            return json.loads(stdout.decode())
        else:
            raise Exception(f"curl failed: {stderr.decode()}")
    except Exception as e:
        raise Exception(f"API request failed: {str(e)}")

async def api_request(base_url: str, endpoint: str, method: str = "GET", data: Optional[dict] = None):
    """Выполняет запрос с авторизацией через aiohttp"""
    async with await create_session() as session:
        url = f"{base_url}{endpoint}"
        
        if method.upper() == "GET":
            async with session.get(url) as response:
                response.raise_for_status()
                return await response.json()
        elif method.upper() == "POST":
            async with session.post(url, json=data) as response:
                response.raise_for_status()
                return await response.json()
        elif method.upper() == "PUT":
            async with session.put(url, json=data) as response:
                response.raise_for_status()
                return await response.json()
        elif method.upper() == "DELETE":
            async with session.delete(url) as response:
                response.raise_for_status()
                return await response.json()

# Пример использования
async def example():
    # Логин через curl
    success = await login_with_curl("https://api.example.com", "admin", "password")
    if not success:
        raise Exception("Login failed")
    
    # Запросы через aiohttp (используют куки из файла)
    users = await api_request("https://api.example.com", "/users")
    
    # Или запросы через curl (если нужно)
    new_user = await api_request_with_curl("https://api.example.com", "/users", "POST", {"name": "John"})