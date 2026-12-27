FROM python:3.12-slim

WORKDIR /app

# Paketler ayrı katmanda: kod değişince yeniden kurulmaz
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Uygulama root yetkisiyle çalışmaz
RUN useradd --create-home appuser
USER appuser

EXPOSE 5001
CMD ["gunicorn", "--bind", "0.0.0.0:5001", "--threads", "4", "app:app"]
