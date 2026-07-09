import json

from extractor import read_document
from extractor import extract_fields
from router import route_claim

file_path = "input/claim3.txt"

text = read_document(file_path)

fields = extract_fields(text)

result = route_claim(fields)

print(json.dumps(result, indent=4))

with open("output/result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)