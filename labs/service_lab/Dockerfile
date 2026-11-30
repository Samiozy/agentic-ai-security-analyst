FROM python:3.12-slim
WORKDIR /app
COPY requirements-lab.txt .
RUN pip install --no-cache-dir -r requirements-lab.txt
COPY local_ftp.py .
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 LAB_BIND_HOST=0.0.0.0
USER 10001:10001
EXPOSE 2121
ENTRYPOINT ["python", "local_ftp.py"]
