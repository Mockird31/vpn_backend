FROM python:3.13.5-alpine3.22

WORKDIR /app

RUN pip3 install poetry

COPY migrations .
COPY src .
COPY .env .

COPY alembic.ini .
COPY makefile .
COPY poetry.lock .
COPY pyproject.toml .

RUN poetry install

CMD ["poetry", "run", "start"]

