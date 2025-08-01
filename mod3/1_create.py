import requests
import json

patients ={
    "patient": {"name": "John", "age": 25, "gender":
        "male"},
  
}
print(f"before serailization, {type(patients)}")
patients_json = json.dumps(patients)
print(f"after serailization, {type(patients_json)}")

fhir_base_url = 'https://server.fire.ly'

headers = {
    'Content-Type': 'application/fhir+json'
}

response = requests.post(fhir_base_url, headers=headers, data=patients_json)

print(type(response))
