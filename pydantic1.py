from pydantic import BaseModel, Field,EmailStr,AnyUrl
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:Annotated[str, Field(max_length=50)]
    age:int
    linkedin_url:AnyUrl
    email:EmailStr
    weight:Annotated[float,Field(gt=0, description="Weight in kg", example=70.5,lt=120,strict=True)]
    height:float
    married:Annotated[bool, Field(description="Is the patient married?")]
    allergies:Optional[List[str]] =None
    contact_details:Dict[str,str]


patient_info={"name":"John Doe","age":30,"weight":70.5,"height":175.0,"married":True,"email":"abc@gmail.com",'linkedin_url':'http://linkedin.com/1322',"contact_details":{"phone":"123-456-7890"}}

patient1= Patient(**patient_info) 

def insert_patient_data(patient: Patient):
    # Here you would typically insert the patient data into a database
    print(patient.name, patient.age,"new patient added successfully!", patient.contact_details, patient.allergies, patient.weight, patient.height, patient.married)

def update_patient_data(patient: Patient):
    # Here you would typically insert the patient data into a database
    print(patient.name, patient.age,"Updated patient data successfully!")

insert_patient_data(patient1)
# update_patient_data(patient1)