from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    pin:str

class Patient(BaseModel):
    name:str
    gender:str
    age:int
    address: Address


address_info = {'street': '123 Main St', 'city': 'Springfield', 'pin': '12345'}

address1=Address(**address_info)

patient_info = {'name': 'John Doe',"gender":"male","age": 30, 'address': address1}

patient1= Patient(**patient_info)

print(patient1.name)
print(patient1.gender)
print(patient1.age) 
print(patient1.address)