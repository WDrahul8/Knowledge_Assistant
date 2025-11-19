import requests
from sample_data import SAMPLE_DOCUMENTS

print("Loading sample data...")
response = requests.post(
    "http://127.0.0.1:8080/ingest",
    json={"documents": SAMPLE_DOCUMENTS}
)
result = response.json()
print(f"Success! Loaded {result['indexed_count']} chunks")
