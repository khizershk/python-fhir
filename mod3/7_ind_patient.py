import json 
import requests
import csv

fhir_base = "https://server.fire.ly"
headers = {
    "Content-Type" : "application/fhir+json"

}

def build_patient(row):
    first_name, last_name = row['name'].split(' ')
    return{
        "resourceType": "Patient",
        "id": row['id'],
        "name": [
            {
                "use" : "official",
                "family" : last_name,
                "given" : [first_name]
                
            }
        ],
        "gender" : row['gender'],
        "birthDate" : row['birthDate']
    }
    
def upload_patients_indival(csv_path):
    with open (csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            patient = build_patient(row)
            patient_id = patient['id']
            url = f"{fhir_base}/Patient/{patient_id}"
            response = requests.put(url, headers=headers, data=json.dumps(patient))
            
            print(f"Patient {patient_id} - Status {response.status_code}")
            if response.ok:
                print(f"Patient {patient_id} - Updated")
            else:
                print(f"Patient failed", response.text)

csv_path = "input/patients.csv"

upload_patients_indival(csv_path)
                