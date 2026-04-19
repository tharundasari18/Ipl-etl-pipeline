import boto3
import time
import os
import datetime
import random

# ================================
# CONFIG
# ================================
BUCKET_NAME = "ipl-auto-upload-pipeline"
S3_PREFIX = "raw"

# ================================
# SETUP S3 CLIENT
# ================================
s3 = boto3.client("s3")

# ================================
# GET DATA PATH (robust)
# ================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data")

# ================================
# READ FILES
# ================================
files = os.listdir(DATA_PATH)

print("🚀 Starting auto upload...\n")

# ================================
# UPLOAD LOOP
# ================================
for file in files:
    if file.endswith(".csv"):
        file_path = os.path.join(DATA_PATH, file)

        # Add timestamp → avoid overwrite + ensure Lambda trigger
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        new_filename = f"{file.replace('.csv', '')}_{timestamp}.csv"

        print(f"Uploading {new_filename}...")

        try:
            s3.upload_file(
                file_path,
                BUCKET_NAME,
                f"{S3_PREFIX}/{new_filename}"
            )

            print(f"✅ Uploaded {new_filename}")

        except Exception as e:
            print(f"❌ Error uploading {file}: {str(e)}")

        # Simulate streaming delay (2–6 sec)
        time.sleep(random.randint(2, 6))

print("\n🎯 All files uploaded successfully!")
