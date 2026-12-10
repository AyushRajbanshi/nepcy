[main.py](https://github.com/user-attachments/files/36161959/main.py)
import mysql.connector

url = input("Enter Website URL: ")

result = "Safe"

if ".xyz" in url:
    result = "Suspicious"
if ".tk" in url:
    result = "Suspicious"
if ".c0m" in url:
    result = "Suspicious"
if "-" in url:
    result = "Suspicious"
if ".c0m" in url:
    result = "Suspicious"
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
    (url, result)
)

db.commit()

print("Result:", result)
url = input("Enter Website URL: ").lower()

score = 0
reasons = []

keywords = [
    "login",
    "loginn",
    "verify",
    "verification",
    "secure",
    "security",
    "account",
    "update",
    "password",
    "signin",
    "otp",
    "banking",
    "wallet",
    "gift",
    "reward",
    "prize",
    "free",
    "bonus",
    "claim",
    "support",
    "helpdesk",
    "recovery"
]

for word in keywords:
    if word in url:
        score += 15
        reasons.append(f"Contains suspicious keyword: {word}")

if ".xyz" in url:
    score += 25
    reasons.append("Uses .xyz domain")

if ".tk" in url:
    score += 25
    reasons.append("Uses .tk domain")

if ".top" in url:
    score += 20
    reasons.append("Uses .top domain")

if url.count(".") > 2:
    score += 20
    reasons.append("Too many subdomains")

if len(url) > 40:
    score += 10
    reasons.append("Unusually long URL")

if "-" in url:
    score += 10
    reasons.append("Contains hyphen")

if any(char.isdigit() for char in url):
    score += 15
    reasons.append("Contains numbers")

if score >= 50:
    result = "HIGH RISK"
elif score >= 25:
    result = "MEDIUM RISK"
else:
    result = "LOW RISK"

print("\nNEPCY Analysis")
print("------------------")
print("Risk Score:", score)
print("Result:", result)

for reason in reasons:
    print("-", reason)
