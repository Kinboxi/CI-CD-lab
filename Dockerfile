FROM python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION PYTHONUNBUFFERED=1
WORKDIR /app
COPY app.py ./app.py
USER 10001:10001
EXPOSE 8000
HEALTHCHECK --interval=3s --timeout=2s --start-period=3s --retries=5 \
  CMD python -c "import urllib.request as request; \
  request.urlopen('http://127.0.0.1:8000/healthz', timeout=1)" || exit 1
CMD ["python", "missing.py"]
