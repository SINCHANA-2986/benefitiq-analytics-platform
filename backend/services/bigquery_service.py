from backend.config import client

def test_connection():
    print("Connecting to BigQuery...\n")

    datasets = list(client.list_datasets())

    print("✅ Connected Successfully!\n")

    for dataset in datasets:
        print(f"Dataset: {dataset.dataset_id}")

if __name__ == "__main__":
    test_connection()