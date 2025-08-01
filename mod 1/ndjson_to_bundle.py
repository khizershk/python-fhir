import json 

def ndjson_to_bundle(ndjson,bunndle_path):
    entries = []
    with open(ndjson, 'r') as f:
        for line in f:
            resource = json.loads(line)
            entries.append({'resource': resource})
    bundle = {'resourceType': 'Bundle', 'entry': entries}
    with open(bunndle_path, 'w') as f:
        json.dump(bundle, f, indent=2)
        
    print(f"Bundle file created at {bunndle_path}")
    
if __name__ == "__main__":
    ndjson_to_bundle("input/patients.ndjson","output/patients_bundle.json")