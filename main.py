from fastapi import Query
from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def hello_fastapi():
    return {"message": "API FastAPI opérationnelle"}

@app.get("/users")
def lister_users():
    return [
        {"id":1 , "name": "alice"},
        {"id":2 , "name": "bob"},
        {"id":3 , "name": "charlie"},
        {"id":4 , "name": "diana"},
        {"id":5 , "name": "edward"},
        {"id":6 , "name": "fatima"},
        {"id":7 , "name": "guillaume"},
        {"id":8 , "name": "hana"},
        {"id":9 , "name": "ismael"},
        {"id":10 , "name": "julien"}
    ]

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"id": user_id}

@app.get("/search")
def search(name: int = Query()):
    return{"search": name}

