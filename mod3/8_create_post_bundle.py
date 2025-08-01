import json 
import requests
import csv

fhir_base = "https://server.fire.ly"
#fhir_base = "https://hapi.fhir.org/baseR4"
#fhir_base ="https://r4.smarthealthit.org"
#fhir_base ="https://inferno.healthit.gov/reference-server/r4"
#fhir_base ="https://demo.aidbox.app/fhir"
#fhir_base ="https://vonk.fire.ly"
#fhir_base ="https://fhir.azurehealthcareapis.com" 
#fhir_base ="https://fhir.nlm.nih.gov/baseR4"

headers = {
    "Content-Type" : "application/fhir+json"

}

def build_patients_resource(row):
    print(f"Converting the individual patients row {row} in fhir server :")
    first_name , last_name = row['name'].split(' ')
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

def bbundle_from_csv(csv_path):
    print(F"Converting the csv file {csv_path} to fhir bundle :")
    nundle = {
        "resourceType" : "Bundle",
        "type" : "batch",
        "entry" : []
        }
    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
             print(f"Converting the individual patients row {row} in fhir server :")
             patient_id = row['id']
             patient_resource =  build_patients_resource(row)
             nundle['entry'].append({
                 "resource" : patient_resource,
                 "request" : {
                     "method" : "PUT",
                     "url" : f"Patient/{patient_id}"
                 }
             }) 
    return nundle

def post_bundle(nundle):
    response = requests.post(fhir_base, headers=headers, data=json.dumps(nundle))
    print(f"status code : {response.status_code}")
    if response.ok:
        
        print(f"Bundle uploading successfully.")
        # print(json.dumps(response.json(), indent=2))
    else:
        print("Error in bundle upload")
        print(response.text)  

csv_path = "input/patients.csv"
print("-----------------------------------------------------")
nundle = bbundle_from_csv(csv_path)
post_bundle(nundle)