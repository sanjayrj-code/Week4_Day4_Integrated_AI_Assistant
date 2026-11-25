
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

CRM_BASE_URL = "http://127.0.0.1:8000"

# Configure automatic retries
retry_strategy = Retry(
    total=3,
    backoff_factor=0.5,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)

session = requests.Session()

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("http://", adapter)
session.mount("https://", adapter)


def get_customer_details(customer_id: int):
    """Retrieve customer details from the Mock CRM API."""

    url = f"{CRM_BASE_URL}/customers/{customer_id}"

    response = session.get(url, timeout=10)

    response.raise_for_status()

    return response.json()
