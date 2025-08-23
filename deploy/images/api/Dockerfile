FROM python:3.13.5-alpine3.22

WORKDIR /app

RUN pip3 install poetry

COPY migrations ./migrations
COPY src ./src
COPY .env .env
COPY alembic.ini .
COPY poetry.lock .
COPY pyproject.toml .
COPY README.md .

RUN poetry install

EXPOSE 8080

CMD ["poetry", "run", "python", "src/main.py"]