from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/search")
#/search?name=Deepak&age=30
def search(name: str = Query(..., description="Name of the person to search for"),
           age: int = Query(..., description="Age of the person to search for")):
    student={"name": name, "age": age}
    return student

