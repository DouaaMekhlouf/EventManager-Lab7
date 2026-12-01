import json
import os

api_base_url = os.environ.get("VITE_API_BASE_URL")

if not api_base_url:
    raise RuntimeError("VITE_API_BASE_URL environment variable is not set")

config = {
    "API_BASE_URL": api_base_url.rstrip("/")
}

with open("/app/config.js", "w", encoding="utf-8") as file:
    file.write("window.APP_CONFIG = ")
    json.dump(config, file)
    file.write(";")

print("Frontend configuration generated successfully.")
