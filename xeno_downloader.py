import os
import pandas as pd
import requests

# Paths
CSV_PATH = "data/corvus_splendens_india_metadata.csv"



AUDIO_FOLDER = "data/audio"

# Create audio folder if it doesn't exist
os.makedirs(AUDIO_FOLDER, exist_ok=True)

# Load metadata
df = pd.read_csv(CSV_PATH)
df.columns = df.columns.str.strip().str.lower()

print(f"Found {len(df)} recordings.")

# Download each recording
for index, row in df.iterrows():
    catalogue_id = row["catalogue number"]

    download_url = f"https://xeno-canto.org/{catalogue_id}/download"
    
    output_path = os.path.join(AUDIO_FOLDER, f"XC{catalogue_id}.mp3")
    
    # Skip if already downloaded
    if os.path.exists(output_path):
        print(f"Skipping XC{catalogue_id} (already exists)")
        continue

    try:
        print(f"Downloading XC{catalogue_id}...")
        response = requests.get(download_url)
        response.raise_for_status()

        with open(output_path, "wb") as f:
            f.write(response.content)

        print(f"Saved XC{catalogue_id}")

    except Exception as e:
        print(f"Failed to download XC{catalogue_id}: {e}")

print("Download complete.")
