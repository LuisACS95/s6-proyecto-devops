FROM python:3.12-slim

WORKDIR /app

# Evita que Python genere archivos .pyc y fuerza salida inmediata de logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    API_PORT=5000

COPY src/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY src/ /app/src/

EXPOSE 5000

CMD ["python", "/app/src/app.py"]