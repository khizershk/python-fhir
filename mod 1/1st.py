import json 
python_string = '{"name": "khizer", "age": 23, "city": "Mysuru"}'


person_dict = json.loads(python_string)
print("types after conversion", type(person_dict))
print("Python dicts :", person_dict)


print("Name ", person_dict["name"])

new_json = json.dumps(person_dict )
print(type(new_json))

print("back to JSON", new_json)

print(json.dumps(person_dict, indent=6))