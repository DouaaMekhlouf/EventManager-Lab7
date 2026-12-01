FROM python:3.10-slim

WORKDIR /app

COPY index.html .
COPY entrypoint.py .

RUN chown -R 1000:1000 /app

USER 1000:1000

EXPOSE 80

CMD ["sh", "-c", "python entrypoint.py && python -m http.server 80"]
