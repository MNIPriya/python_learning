from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name:str
    price:int
    is_offer :bool = False
    password :str ="don't show this "
class ItemResponse(BaseModel):
    name:str
    price:int
    is_offer :bool = False

class Student(BaseModel):
    name:str
    id :str
    marks:int
    login :str ="enter your student details"
class StudentResponse(BaseModel):
    name:str
    id :str
    marks:int
    
@app.post("/items/", response_model=ItemResponse)
def create_item(item: Item):
    return item


@app.post("/Student",response_model = StudentResponse)
def Student(section: Student):
    return section

