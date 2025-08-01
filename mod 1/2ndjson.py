person = {
    "name" :{
        "firstname" : "Khizr",
        "lastname" : "Shaikh"
        
    },
    "contacts" : [
        {"type":"email" , "value" : "khi@example.com"},
        {"type":"phone" , "value" : "1234567890"}
    ]
    
}

print("First name",person["name"]["firstname"])

for contact in person["contacts"]:
    print(f"{contact['type']} : {contact['value']}")


