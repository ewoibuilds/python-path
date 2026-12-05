FROM python:3.15-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY api ./api
COPY migrations ./migrations
RUN useradd --create-home app
USER app
EXPOSE 8000
CMD ["fastapi", "run", "api/main.py", "--port", "8000"]
