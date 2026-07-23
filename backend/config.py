from google.cloud import bigquery
from google.oauth2 import service_account

PROJECT_ID = "benefit-iq-503109"
DATASET_ID = "benefit_iq"

credentials = service_account.Credentials.from_service_account_file(
    "backend/service-account.json"
)

client = bigquery.Client(
    project=PROJECT_ID,
    credentials=credentials
)