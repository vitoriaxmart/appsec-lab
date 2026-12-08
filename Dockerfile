FROM python:3.11-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m lab
COPY app.py test_app.py ./
COPY templates/ ./templates/
COPY static/ ./static/
USER lab
CMD ["python", "app.py"]
