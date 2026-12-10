import csv

trusted_sites = []

with open("panda.csv/csvpanda.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        trusted_sites.append(row["Domain"].lower())

print(trusted_sites[:10])
