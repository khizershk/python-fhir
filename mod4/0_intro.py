from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName

name = HumanName.model_construct()
name.family = "Smith"
name.given = ["John"]

patient = Patient.model_construct()
patient.id = "patient-001"
patient.name = [name]
patient.gender = "male"

print(patient.model_dump_json(indent=2))

'''
import json
from fhir.resources.observation inport Observation

with open("input/observation.json)as f :
data = json.load(f)


'''