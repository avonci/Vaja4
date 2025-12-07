# Osnovna uradna Python slika
FROM python:3.12-slim

# Nastavitve, da ne dela .pyc in da sproti piše loge
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Delovni direktorij v kontejnerju
WORKDIR /app

# Najprej kopiramo requirements in namestimo odvisnosti
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Nato kopiramo še preostalo kodo
COPY . .

# Nastavimo port (uporablja ga app.py)
ENV PORT=5000

# Odpremo port 5000
EXPOSE 5000

# Zaženemo aplikacijo
CMD ["python", "app.py"]
