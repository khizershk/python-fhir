import requests 
import time

fhir_base = "https://server.fire.ly"
headers = {
    "Accept": "application/fhir+json"
   
}

def fetch_all_patients():
    url=f"{fhir_base}/Patient?_count=50"
    all_patients=[]
    
    while url:
        response=requests.get(url,headers=headers)
        print(url)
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
fetch_all_patients() 

            
