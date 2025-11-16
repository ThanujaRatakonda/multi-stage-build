FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/msb --no-cache-dir -r requirements.txt

FROM python:3.11-slim
COPY --from=builder /msb /usr/local
COPY . .
EXPOSE 3000
CMD ["python", "main.py"]

