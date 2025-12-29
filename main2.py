# path and query
from fastapi import FastAPI

app = FastAPI()


@app.get("/home")
async def root(name):
    return{
        "message": f"Hello NTI welcome ,My Name is{name}"
    }