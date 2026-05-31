from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates   

app = FastAPI()

templates = Jinja2Templates(directory="templetes")


posts:list[dict] = [
    {
        "id":1,
        "author":"corey ",
        "title":"FastAPI is awesome"
    },
    {
        "id":2,
        "author":"jane",
        "title":"python is great"
    }
]

@app.get("/api/posts")
def get_posts():
    return posts

""" @app.get("/", response_class= HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class= HTMLResponse,include_in_schema=False)
def home():
    return f"<h1>{posts[0]['title']}</h1>"    """
@app.get("/",  include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts,"title":"home"})    

@app.get("/login")
def login():
    return {"message":"login to your account"}      