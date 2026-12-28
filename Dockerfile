FROM python:3.15-slim

ENV TZ=Europe/Sarajevo
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends libgomp1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]