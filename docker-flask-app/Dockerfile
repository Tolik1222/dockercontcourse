# Базовий образ
FROM python:3.12-slim

# Встановлення робочої директорії
WORKDIR /app

# Копіювання файлів до контейнера
COPY requirements.txt app.py /app/

# Встановлення залежностей
RUN pip install --no-cache-dir -r requirements.txt

# Відкриття порту для Flask
EXPOSE 5000

# Запуск додатка
CMD ["python", "app.py"]

