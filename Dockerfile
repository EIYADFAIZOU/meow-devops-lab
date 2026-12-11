FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY app.py .
RUN useradd --system --uid 10001 appuser
USER appuser
EXPOSE 8000
CMD ["python", "app.py"]
