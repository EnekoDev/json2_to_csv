import os
import json
import csv

JSON_URL = os.environ['CSV_URL']
CSV_URL = os.environ['CSV_URL']

with open(JSON_URL, 'r', encoding='utf-8') as f:
    raw_data = json.load(f)

afiliados_dict = raw_data["data"]["api::afiliado.afiliado"]

records = [flatten_json(record) for record in afiliados_dict.values()]

fieldnames = sorted(set(key for record in records for key in record.keys()))

with open(CSV_URL, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print("JSON2 converted to CSV")


def flatten_json(y, parent_key='', sep='.'):
    items = []
    if not isinstance(y, dict):
        return {parent_key: y} if parent_key else {'value': y}
    for k, v in y.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_json(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            items.append((new_key, ', '.join(map(str, v))))
        else:
            items.append((new_key, v))
    return dict(items)