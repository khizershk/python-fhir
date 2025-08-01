import csv
import os



def read_csv(file_path):
    with open(file_path, mode='r', newline='') as f:
        reader = csv.DictReader(f)
        print(type(reader))
        for row in reader:
            print(f"patients ID : {row['id']}")
            print(f"First Name : {row['name']}")
            print(f"Gender : {row['gender']}")
            print(f"DOB : {row['birthDate']}")
            print("-" * 30)


def write_csv(new_patients, file_path="input/patients.csv"):
    print(f"Adding new patients to {new_patients}")
    file_exists = os.path.isfile(file_path) and os.path.getsize(file_path) > 0

    with open(file_path, "a", newline="") as f:
        fieldnames = ["id", "name", "gender", "birthDate"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if not file_exists:  # Write header only for new/empty file
            writer.writeheader()

        writer.writerows(new_patients)

    print("CSV written successfully!")

if __name__ == "__main__":
    read_csv("input/patients.csv")# Read patients.csv


    write_csv([{"id": 21, "name": "John Doe", "gender": "Male", "birthDate": "1990-01-01"}])
    
    """
    1. csv.DictReader is a helper class in Python’s built-in csv module that reads a CSV file into a sequence of dictionaries, 
where keys are taken from the header row.

2. csv.reader (list) : sequence of list you need to manually map the headers here good when headers dont matter 

3. 'a' mode → Appends new rows (doesn't delete existing ones)
4. Always check if the file exists before writing headers to avoid duplicates
"""