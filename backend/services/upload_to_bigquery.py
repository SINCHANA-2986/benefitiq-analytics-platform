from google.cloud import bigquery
from backend.config import client

def upload_csv(csv_path, table_name):
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition="WRITE_TRUNCATE",
    )

    table_id = f"{client.project}.benefit_iq.{table_name}"

    with open(csv_path, "rb") as source_file:
        job = client.load_table_from_file(
            source_file,
            table_id,
            job_config=job_config,
        )

    job.result()

    print(f"✅ Uploaded {table_name}")


if __name__ == "__main__":
    upload_csv("data/customers.csv", "customers")
    upload_csv("data/transactions.csv", "transactions")
    upload_csv("data/benefit_catalog.csv", "benefit_catalog")