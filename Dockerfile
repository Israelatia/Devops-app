FROM python:3.9-slim

# זה השלב שחסר - התקנת הספרייה בתוך האימג'
RUN pip install flask

WORKDIR /app
COPY python.py .

CMD ["python", "python.py"]