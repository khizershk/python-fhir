import requests


fhir_url = "https://server.fire.ly/Patient"
headers = {
    'Content-Type': 'application/fhir+json'
}
patient_id = "6b478870-0ce4-4801-905f-56bb067b1401"
response = requests.get(f"{fhir_url}/{patient_id}")

print(type(response))

print(f"Status :",response.status_code)
if response.status_code == 200:
    print(f"Patients with Id :{patient_id} found \n")
    print(f"Patient Resource : \n",response.json())
else:
    print(f"Patient with Id :{patient_id} not found")