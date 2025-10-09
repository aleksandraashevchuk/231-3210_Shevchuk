FROM python:3.11-slim

# не писать .pyc и не буферизовать вывод
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# сначала зависимости из корневого requirements.txt (лучший кэш слоёв)
COPY ../requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# затем исходники бэкенда
COPY . /app

# запускаем gunicorn на 8000
CMD ["gunicorn", "lab1.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--threads", "4", "--timeout", "60"]
