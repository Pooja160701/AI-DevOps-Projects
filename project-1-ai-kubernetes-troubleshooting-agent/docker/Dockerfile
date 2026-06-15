FROM python:3.10-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements/base.txt

EXPOSE 8000

CMD ["uvicorn", "app.main_api:app", "--host", "0.0.0.0", "--port", "8000"]