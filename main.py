from fastapi import FastAPI,Path,HTTPException,Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional

app=FastAPI()

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


class Patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient is living')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


    @computed_field
    @property
    def verdict(self)-> float:
        if self.bmi < 12.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Normal"
        else:
            return "Obese"
def load_data():
    with open("patient.json", "r") as file:
        data = json.load(file)

    return data

def save_data(data):

    with open("patient.json", "w") as file:
        json.dump(data, file)

@app.get("/")
def hello():
    return {"message": "Hello, World! This is my First FastAPI App!"}


@app.get("/about")
def about():
    return {"message": "In this i will sending update about my learnig and ."}

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', example='P001')):
    # load all the patients
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_patients(sort_by:str = Query(..., description='Sort patients by height,weight,bmi'),order: str = Query('asc', description='Order of sorting: asc or desc')):
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid fields are: {', '.join(valid_fields)}")

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail=f"Order must be 'asc' or 'desc'")
    
    data = load_data()

    sort_order=True if order=="desc" else False

    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)

    return sorted_data  


@app.post("/create")
def create_patient(patient:Patient):
    data=load_data()
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Patient with this ID already exists")
    
    data[patient.id]=patient.model_dump(exclude=["id"])

    save_data(data)

    return JSONResponse(status_code=201,content={"message":"Patient created successfully"})


@app.put("/edit/{patient_id}")
def update_patient(patient_id:str,patient_update:PatientUpdate):
    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient not found")
    
    existing_patient_info=data[patient_id]

    updated_patient_model=patient_update.model_dump(exclude_unset=True)

    
    for key,value in updated_patient_model.items():
        existing_patient_info[key]=value

    existing_patient_info['id']=patient_id

    patient_pydaantic_obj=Patient(**existing_patient_info)

    existing_patient_info=patient_pydaantic_obj.model_dump(exclude=["id"])

    data[patient_id]=existing_patient_info
    save_data(data)

    return JSONResponse(status_code=200,content={"message":"Patient updated successfully"})

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id:str):
    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient not found")
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200,content={"message":"Patient deleted successfully"})