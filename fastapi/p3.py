from sqlmodel import SQLModel , field
from typing import Optional
from contextlib import _AsyncGeneratorContextManager  

class Item(SQLModel,table = True):
    id :Optional[int] = field(default = None)
    name:str
    price:float
    is_offer : bool =False 