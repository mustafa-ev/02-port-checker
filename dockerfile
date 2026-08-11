FROM python:3.10-slim

WORKDIR /app

COPY port_kontrol.py .

CMD ["python", "port_kontrol.py"]