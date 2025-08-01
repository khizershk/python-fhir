import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import requests
from config import FHIR_BASE_URL, HEADERS
patient_id = "P001-khi"
url = f"{FHIR_BASE_URL}/Patient/{patient_id}"
response = requests.delete(url, headers=HEADERS)
print(response.status_code)

print(f"Patient got deleted with id :{patient_id}")