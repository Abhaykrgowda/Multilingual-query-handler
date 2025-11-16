# Script-like helpers to build the index from local files (simplified)
import os
from ingestion.chunking import chunk_and_index_bytes




def index_directory(path: str):
for fname in os.listdir(path):
fp = os.path.join(path, fname)
if os.path.isfile(fp):
with open(fp, "rb") as f:
chunk_and_index_bytes(f.read(), filename=fname, source="local_dir")


if __name__ == "__main__":
index_directory("./sample_docs")