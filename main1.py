from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class User(BaseModel):
    id:int
    name:str
    age:int

@app.get("/")
def my_api():
    return {"message":"helloo"}

@app.post("/")
def my_post_api(body:str):
    #return {"message":"this is my post api"}
    return body

@app.post("/user")
def func2(user:User):
    return {"message":"posttt","data":user}

@app.post("/user/{id}")
def func2(id:int):
    return {"message":"posttt"}