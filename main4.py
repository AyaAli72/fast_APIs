# query
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root(name):
    return{
        "message": f"Hello NTI,My Name is{name} in domain"
    }