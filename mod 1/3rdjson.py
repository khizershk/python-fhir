import json 

with open("input/sam.json","r") as f:
    data = json.load(f)
    
print(type(data))

print("Name form files :",data.get("name"))

data["age"] = 23

with open("output/sam.json","w") as f:
    json.dump(data,f,indent=2)
    
print("file saffe to output ")
    