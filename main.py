from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_root():
    """Our root endpoint."""
    return {"HELLO": "HELL"}
