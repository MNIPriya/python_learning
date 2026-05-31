from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def index():
    return {'data':{'name':'server'}}

@app.get("/about")

def about():
    return {'data':{'name':'about'}}

@app.get('/blog/{id}/comments ')

def show(id):
    return{'data':id} 