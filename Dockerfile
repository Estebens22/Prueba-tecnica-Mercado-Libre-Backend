FROM python:3.11-slim

# Evita logs innecesarios y bytecode
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Dependencias del sistema (lightgbm)
RUN apt-get update && apt-get install -y \
  build-essential \
  libgomp1 \
  && rm -rf /var/lib/apt/lists/*

# Copiar requirements e instalar deps
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copiar el código
COPY app ./app

# Exponer puerto
EXPOSE 8000

# Comando de arranque
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]