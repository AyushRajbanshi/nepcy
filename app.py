[app.py](https://github.com/user-attachments/files/36161896/app.py)
import csv
import os
from urllib.parse import urlparse
import mysql.connector
from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "panda.csv", "csvpanda.csv")


def clean_domain(raw_value) -> str:
    if raw_value is None:
        return ""
    value = str(raw_value).strip().lower()
    if not value:
        return ""
    if "://" not in value:
        value = "http://" + value
    parsed = urlparse(value)
    host = (parsed.hostname or "").strip().lower()
    if not host:
        host = value.split("/")[0].split(":")[0].strip()
    if host.startswith("www."):
        host = host[4:]
    return host.rstrip(".")


def load_trusted_sites(csv_path: str = CSV_PATH) -> set[str]:
    sites = set()
    if not os.path.exists(csv_path):
        return sites

    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            with open(csv_path, "r", encoding=enc, newline="") as file:
                sample = file.read(4096)
                file.seek(0)
                delimiter = ";" if sample.count(";") > sample.count(",") else ","
                reader = csv.DictReader(file, delimiter=delimiter)

                for row in reader:
                    if not row:
                        continue
                    domain_cell = None
                    for key, val in row.items():
                        clean_key = (key or "").strip().lstrip("\ufeff").lower()
                        if clean_key in {"domain", "domains", "url", "website"}:
                            domain_cell = val
                            break
                    cleaned = clean_domain(domain_cell)
                    if cleaned:
                        sites.add(cleaned)
            break
        except UnicodeDecodeError:
            continue

    return sites


def is_trusted_domain(host: str, trusted_set: set[str]) -> bool:
    if not host or not trusted_set:
        return False
    if host in trusted_set:
        return True
    parts = host.split(".")
    for i in range(1, len(parts) - 1):
        if ".".join(parts[i:]) in trusted_set:
            return True
    return False


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    score = 0

    if request.method == "POST":
        trusted_sites = load_trusted_sites()
        raw_input = request.form.get("url", "")
        cleaned_url = clean_domain(raw_input)

        if is_trusted_domain(cleaned_url, trusted_sites):
            result = "✅ TRUSTED WEBSITE"
            score = 0
        else:
            result = "⚠️ NOT TRUSTED WEBSITE"
            score = 50

        db = mysql.connector.connect(
            host="localhost",
            port=3301,
            user="root",
            password="cyber123",
            database="nepcy"
        )
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO scans (input_text, result) VALUES (%s, %s)",
            (cleaned_url or raw_input.strip(), result)
        )
        db.commit()
        cursor.close()
        db.close()

    return render_template("index.html", result=result, score=score)


if __name__ == "__main__":
    app.run(debug=True)
