# small builder to index sample docs
from ingestion.embed_index import index_directory


if __name__ == "__main__":
index_directory("./sample_docs")
print("Indexing finished")