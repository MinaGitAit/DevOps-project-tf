FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/common services/common
COPY services/payment_service services/payment_service
RUN useradd --create-home appuser
USER appuser
EXPOSE 8006
CMD ["uvicorn", "services.payment_service.main:app", "--host", "0.0.0.0", "--port", "8006"]
