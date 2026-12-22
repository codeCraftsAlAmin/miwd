from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_checker():
    return {"status": "Ok"}
