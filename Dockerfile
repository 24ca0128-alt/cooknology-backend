FROM python:3.11-slim

WORKDIR /app

# English comment: system deps for psycopg2 / opencv / tensorflow runtime
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libgomp1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app

# English comment: production env
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["gunicorn", "-c", "gunicorn.conf.py", "wsgi:app"]
