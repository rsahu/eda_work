from fastapi import FastAPI
from .datasets import load_dataset

app=FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/load/{name}")
def load(name:str):
    df=load_dataset(name)
    return {"rows":len(df),"columns":list(df.columns)}
