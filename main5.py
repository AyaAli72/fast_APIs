# payload
from fastapi import FastAPI
from pydantic import BaseModel

class fastpayload(BaseModel):
    name: str
    age: int

app = FastAPI()


@app.post("/home")
async def root(item:fastpayload):
    return{
        "message": f"Hello NTI,My Name is{item.name}, and my age is {item.age}"
    }