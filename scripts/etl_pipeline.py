import requests
from pathlib import Path
from datetime import datetime, timedelta

def download_file(url, out_path):
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(out_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024*1024):
                if chunk:
                    f.write(chunk)

if __name__ == "__main__":
    # Use August 2025 (latest available dataset)
    year = 2025
    month = "08"

    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{year}-{month}.parquet"
    out_path = f"raw/yellow_{year}-{month}.parquet"

    print(f"Downloading {url} ...")
    download_file(url, out_path)
    print(f"✅ Download complete! File saved to {out_path}")

