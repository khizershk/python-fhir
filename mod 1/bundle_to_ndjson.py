import json 

def bundle_to_ndjson(bundle_path, ouput_ndjson_path):
    with open(bundle_path) as f:
        bundle = json.load(f)
    
    with open(ouput_ndjson_path,'w') as f:
        for entry in bundle.get('entry',[]):
            resource = entry.get('resource')
          
            if resource:
                f.write(json.dumps(resource))
                f.write('\n')

    print(f"Bundle file created at {ouput_ndjson_path}")

if __name__ == '__main__':
    bundle_to_ndjson('output/patients_bundle.json',
                     'output/extracted_patients.ndjson')