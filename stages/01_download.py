import requests
import os

url = "https://www.guidetopharmacology.org/DATA/interactions.csv"
output_path = "download/interactions.csv"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Downloading {url} to {output_path}...")
response = requests.get(url)
response.raise_for_status()

with open(output_path, "wb") as f:
    f.write(response.content)

print("Download complete.")
