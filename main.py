# no query no parameter
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return{
        "message": "Hello NTI,My Name is domain"
    }