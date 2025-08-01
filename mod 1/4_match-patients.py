import json 
import csv 

def load_csv_ids(file_path):
    ids = set()
    with open(file_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            ids.add(row['id'])
    return ids

def find_matching_patients(json_path,patient_ids):
    with open(json_path) as f:
        data = json.load(f)
    print("Matching Patients")
    for entry in data.get('entry',[]):
        resource = entry.get('resource',{})
        if resource.get('resourceType') == 'Patient' and resource.get('id') in patient_ids:
            name = resource.get('name',[{}])[0]
            given = name.get('given',[''])[0]
            family = name.get('family','')
            print(f"Matched : {given} {family}(ID : {resource.get('id')})")
            
            
if __name__ == "__main__":
    patient_ids = load_csv_ids("input/patients.csv")
    find_matching_patients("input/fhir_bundle.json",patient_ids)
    