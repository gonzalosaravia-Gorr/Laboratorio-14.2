from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": "Backend SMAT funcionando"}

@app.get("/lecturas/")
def lecturas():
    return {"estado": "ok"}
