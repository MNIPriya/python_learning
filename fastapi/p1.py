from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"hello": "world"}

@app.get("/items/{item_id}")
def read_item (item_id : int, q: str= None):
    return {"item_id":item_id,"query":q}


@app.get("/marks/{marks}")
def marks(marks:int,q :str = None):
    return {"your marks":marks,"query":q}
#optional type query 
@app.get("/products/")
def list_products(skip:int = 0,limit :int = 10):
    return {"skip " :skip,"limit ": limit}
@app.get("/home/")
def home(login:str = "hello world",logout:str ="hi i am"):
    return{"login":login,"logout":logout}
