FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

COPY app.py .

CMD ["python", "app.py"]