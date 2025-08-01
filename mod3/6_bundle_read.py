import requests
import json  


fhir_base = "https://server.fire.ly"
header = {
    "accept": "application/fhir+json"
    
} 

def fetch_filtered_patients(gender=None,last_updated_after=None):
    query_params = []
    
    if gender:
        query_params.append(f"gender={gender}")
    
    if last_updated_after:
        query_params.append(f"_lastUpdated={last_updated_after}")
    
    query_params.append(f"_count=50")
    query_strig = "&".join(query_params)
    url=f"{fhir_base}/Patient?{query_strig}"
    
    print(url)
    all_patients = []
    
    while url:
        response = requests.get(url,headers=header)
        print(response.status_code)
        if response.status_code != 200:
            print(f"Error fetching patients:{response.status_code}")
            break
        
        bundle=response.json()
        entires=bundle.get("entry",[])
        print(len(entires))
        all_patients.extend(entires)
        
        next_link = None
        for link in bundle.get("link",[]):
            if link.get("relation")=="next":
                next_link=link.get("url")
                break
        url=next_link
    return all_patients

patients = fetch_filtered_patients(gender="male",last_updated_after="2025-07-28")

def print_patients_name(patients):
    print("lengnt of patients",len(patients))
    for i,entry in enumerate(patients,1):
        patients = entry.get("resource",{})
        name = patients.get("name",{})
    
    if name:
        human_name = name[0]
        given = " ".join(human_name.get("given",[])) 
        family = human_name.get("family"," ")
        full_name = f"{given} {family}".strip()
    else:
        full_name = "Unknown"
    
    print(f"{i}. {full_name}")

print_patients_name(patients)
        
with open("output/filtered_bundlle.json","w") as f:
    json.dump(patients,f,indent=2)
    print("written file")

print("Total male patients:",{len(patients)})
