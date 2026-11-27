FROM python:3.11-slim

WORKDIR /app

COPY . /app

EXPOSE 8088

# Запуск встроенного REST API сервера базы знаний (без внешних зависимостей)
CMD ["python3", "api_server.py"]
